import pytest
import json
from unittest.mock import AsyncMock, patch, MagicMock
from tools.fix_error import fix_error, parse_llm_json, _remove_markdown, _extract_json_substring
import logging


# ============================================================================
# Tests for Helper Functions
# ============================================================================

class TestRemoveMarkdown:
    """Tests for _remove_markdown helper function."""
    
    def test_remove_markdown_json_fences(self):
        """Test removing ```json fences."""
        text = '```json\n{"key": "value"}\n```'
        result = _remove_markdown(text)
        assert result == '{"key": "value"}'
        assert "```" not in result
    
    def test_remove_markdown_python_fences(self):
        """Test removing ```python fences."""
        text = '```python\ndef foo():\n    pass\n```'
        result = _remove_markdown(text)
        assert result == 'def foo():\n    pass'
        assert "```" not in result
    
    def test_remove_markdown_plain_fences(self):
        """Test removing ``` fences without language."""
        text = '```\n{"test": true}\n```'
        result = _remove_markdown(text)
        assert result == '{"test": true}'
        assert "```" not in result
    
    def test_remove_markdown_extra_whitespace(self):
        """Test removing extra whitespace."""
        text = '   ```json\n\n{"key": "value"}\n\n```   '
        result = _remove_markdown(text)
        assert result == '{"key": "value"}'
    
    def test_remove_markdown_empty_string(self):
        """Test handling empty string."""
        result = _remove_markdown("")
        assert result == ""


class TestExtractJsonSubstring:
    """Tests for _extract_json_substring helper function."""
    
    def test_extract_json_basic(self):
        """Test extracting basic JSON object."""
        text = '{"key": "value"}'
        result = _extract_json_substring(text)
        assert result == '{"key": "value"}'
    
    def test_extract_json_with_prefix(self):
        """Test extracting JSON with text prefix."""
        text = 'Here is the JSON: {"key": "value"}'
        result = _extract_json_substring(text)
        assert result == '{"key": "value"}'
    
    def test_extract_json_nested(self):
        """Test extracting nested JSON object."""
        text = 'Here: {"outer": {"inner": "value"}} End'
        result = _extract_json_substring(text)
        assert result == '{"outer": {"inner": "value"}}'
    
    def test_extract_json_no_braces(self):
        """Test handling text without braces."""
        text = 'No JSON here'
        result = _extract_json_substring(text)
        assert result == text


class TestParseLlmJson:
    """Tests for parse_llm_json helper function."""
    
    def test_parse_perfect_json(self):
        """Test parsing perfect JSON."""
        response = '{"language": "Python", "corrected_code": "x = 1"}'
        result = parse_llm_json(response)
        assert result["language"] == "Python"
        assert result["corrected_code"] == "x = 1"
    
    def test_parse_json_with_json_fences(self):
        """Test parsing JSON inside ```json fences."""
        response = '```json\n{"language": "Python", "corrected_code": "x = 1"}\n```'
        result = parse_llm_json(response)
        assert result["language"] == "Python"
        assert result["corrected_code"] == "x = 1"
    
    def test_parse_json_with_plain_fences(self):
        """Test parsing JSON inside ``` fences."""
        response = '```\n{"language": "JavaScript", "corrected_code": "let x = 1"}\n```'
        result = parse_llm_json(response)
        assert result["language"] == "JavaScript"
    
    def test_parse_json_with_prefix_text(self):
        """Test parsing JSON with explanation before it."""
        response = 'Here is the corrected code:\n{"language": "Python", "corrected_code": "x = 1"}'
        result = parse_llm_json(response)
        assert result["language"] == "Python"
    
    def test_parse_json_with_both_text(self):
        """Test parsing JSON surrounded by text."""
        response = 'Here is the fix:\n```json\n{"language": "Java", "corrected_code": "int x = 1;"}\n```\nDone!'
        result = parse_llm_json(response)
        assert result["language"] == "Java"
    
    def test_parse_json_empty_string(self):
        """Test parsing empty string."""
        with pytest.raises(ValueError, match="Empty or invalid"):
            parse_llm_json("")
    
    def test_parse_json_invalid_json(self):
        """Test parsing invalid JSON."""
        response = '{"language": "Python", "corrected_code": "x = 1" INVALID}'
        with pytest.raises(ValueError):
            parse_llm_json(response)


# ============================================================================
# Tests for Retry Logic
# ============================================================================

@pytest.mark.asyncio
async def test_fix_error_retry_succeeds():
    """Test that fix_error retries on invalid JSON and succeeds."""
    
    query = "Fix this code"
    code = "def foo():\n    print(hello"
    
    first_response = "Here is the fix: Invalid JSON"
    second_response = json.dumps({
        "language": "Python",
        "corrected_code": 'def foo():\n    print("hello")',
        "changes": ["Added quotes around hello"],
        "explanation": "Fixed the missing string quotes",
        "best_practices": ["Always quote strings"]
    })
    
    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.side_effect = [first_response, second_response]
        
        result = await fix_error(query, code)
        
        assert result["language"] == "Python"
        assert "corrected_code" in result
        assert mock_llm.call_count == 2


@pytest.mark.asyncio
async def test_fix_error_retry_fails_fallback():
    """Test that fix_error falls back when both attempts fail."""
    
    query = "Fix this code"
    code = "def foo():\n    print(hello"
    
    invalid_response = "This is not valid JSON at all"
    
    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.side_effect = [invalid_response, invalid_response]
        
        result = await fix_error(query, code)
        
        assert result["language"] == "Python"
        assert result["corrected_code"] == code
        assert len(result["changes"]) == 0
        assert "LLM did not return valid JSON" in result["explanation"]


@pytest.mark.asyncio
async def test_fix_error_markdown_handling():
    """Test that fix_error handles markdown responses correctly."""
    
    query = "Fix this Python code"
    code = "x = "
    
    markdown_response = '''```json
{
    "language": "Python",
    "corrected_code": "x = 1",
    "changes": ["Added value"],
    "explanation": "Added missing value",
    "best_practices": ["Always initialize variables"]
}
```'''
    
    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.return_value = markdown_response
        
        result = await fix_error(query, code)
        
        assert result["language"] == "Python"
        assert result["corrected_code"] == "x = 1"
        assert result["changes"] == ["Added value"]


@pytest.mark.asyncio
async def test_fix_error_logging_raw_response(caplog):
    """Test that fix_error logs the raw LLM response."""
    
    query = "Fix this code"
    code = "error code"
    
    mock_response = json.dumps({
        "language": "Python",
        "corrected_code": "fixed code",
        "changes": ["change 1"],
        "explanation": "Fixed",
        "best_practices": ["practice 1"]
    })
    
    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.return_value = mock_response
        
        with caplog.at_level(logging.DEBUG):
            result = await fix_error(query, code)
        
        assert any("RAW_LLM_RESPONSE" in record.message for record in caplog.records)


@pytest.mark.asyncio
async def test_fix_error_logging_metrics(caplog):
    """Test that fix_error logs detailed metrics."""
    
    query = "Fix code"
    code = "x = "
    
    mock_response = json.dumps({
        "language": "Python",
        "corrected_code": "x = 1",
        "changes": ["fix"],
        "explanation": "Fixed",
        "best_practices": ["practice"]
    })
    
    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.return_value = mock_response
        
        with caplog.at_level(logging.INFO):
            result = await fix_error(query, code)
        
        log_messages = " ".join([record.message for record in caplog.records])
        
        assert "request_id=" in log_messages
        assert "llm_response_length=" in log_messages
        assert "attempt=" in log_messages
        assert "json_parsing=SUCCESS" in log_messages
        assert "fallback_used=NO" in log_messages
        assert "execution_time=" in log_messages


@pytest.mark.asyncio
async def test_fix_error_python():
    """Test fix_error with Python code containing an error."""
    
    query = "This code has a syntax error"
    code = """def hello():
    print("Hello"
    return True
"""

    mock_response = json.dumps({
        "language": "Python",
        "corrected_code": 'def hello():\n    print("Hello")\n    return True',
        "changes": ["Added missing closing parenthesis on line 2"],
        "explanation": "The print statement was missing a closing parenthesis.",
        "best_practices": ["Always ensure matching parentheses"]
    })

    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.return_value = mock_response

        result = await fix_error(query, code)

        assert result["language"] == "Python"
        assert "corrected_code" in result
        assert len(result["changes"]) > 0
        assert len(result["explanation"]) > 0
        assert len(result["best_practices"]) > 0


@pytest.mark.asyncio
async def test_fix_error_javascript():
    """Test fix_error with JavaScript code."""
    
    query = "Fix this JavaScript error"
    code = """function greet(name) {
  console.log('Hello, ' + name)
  return name
}
"""

    mock_response = json.dumps({
        "language": "JavaScript",
        "corrected_code": "function greet(name) {\n  console.log('Hello, ' + name);\n  return name;\n}",
        "changes": ["Added missing semicolons after statements"],
        "explanation": "JavaScript requires semicolons after statements for best practices.",
        "best_practices": ["Use semicolons consistently", "Use const/let instead of var"]
    })

    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "JavaScript"}
        mock_llm.return_value = mock_response

        result = await fix_error(query, code)

        assert result["language"] == "JavaScript"
        assert "corrected_code" in result


@pytest.mark.asyncio
async def test_fix_error_java():
    """Test fix_error with Java code."""
    
    query = "Fix this Java code"
    code = """public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello World")
    }
}
"""

    mock_response = json.dumps({
        "language": "Java",
        "corrected_code": 'public class HelloWorld {\n    public static void main(String[] args) {\n        System.out.println("Hello World");\n    }\n}',
        "changes": ["Added missing semicolon after print statement"],
        "explanation": "Java requires semicolons at the end of statements.",
        "best_practices": ["Always use semicolons"]
    })

    with patch('tools.fix_error.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.fix_error.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Java"}
        mock_llm.return_value = mock_response

        result = await fix_error(query, code)

        assert result["language"] == "Java"
        assert "corrected_code" in result
