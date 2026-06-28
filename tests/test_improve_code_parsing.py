import pytest
import json
from unittest.mock import AsyncMock, patch
from tools.improve_code import improve_code


@pytest.mark.asyncio
async def test_plain_json_parsing():
    code = "x = 1"
    response = json.dumps({
        "language": "Python",
        "optimized_code": "x = 1",
        "improvements": ["No changes required"],
        "complexity": {"time": "O(1)", "space": "O(1)"},
        "best_practices": ["Keep code simple"]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        mock_detect.return_value = {"language": "Python"}
        mock_llm.return_value = response

        result = await improve_code(code)
        assert result["language"] == "Python"
        assert result["optimized_code"] == "x = 1"


@pytest.mark.asyncio
async def test_json_inside_markdown():
    code = "let x = 1"
    response = '```json\n' + json.dumps({
        "language": "JavaScript",
        "optimized_code": "let x = 1;",
        "improvements": ["Added semicolon"],
        "complexity": {"time": "O(1)", "space": "O(1)"},
        "best_practices": ["Use semicolons"]
    }) + '\n```'

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        mock_detect.return_value = {"language": "JavaScript"}
        mock_llm.return_value = response

        result = await improve_code(code)
        assert result["language"].lower().startswith("javascript")
        assert result["optimized_code"] == "let x = 1;"


@pytest.mark.asyncio
async def test_invalid_json_then_retry_success():
    code = "def foo(): pass"
    first = "Not JSON at all"
    second = json.dumps({
        "language": "Python",
        "optimized_code": "def foo():\n    pass",
        "improvements": ["Formatting"],
        "complexity": {"time": "O(1)", "space": "O(1)"},
        "best_practices": ["Format code"]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        mock_detect.return_value = {"language": "Python"}
        mock_llm.side_effect = [first, second]

        result = await improve_code(code)
        assert result["language"] == "Python"
        assert result["optimized_code"].strip().startswith("def foo")


@pytest.mark.asyncio
async def test_invalid_json_retry_fails_fallback():
    code = "int main() {"
    invalid = "no json"

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        mock_detect.return_value = {"language": "C++"}
        mock_llm.side_effect = [invalid, invalid]

        result = await improve_code(code)
        assert result["language"] == "C++"
        assert result["optimized_code"] == code
        assert result["improvements"] != []


@pytest.mark.asyncio
async def test_java_example():
    code = "public class A {}"
    response = json.dumps({
        "language": "Java",
        "optimized_code": "public class A {}",
        "improvements": ["No changes"],
        "complexity": {"time": "O(1)", "space": "O(1)"},
        "best_practices": ["Follow Java conventions"]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        mock_detect.return_value = {"language": "Java"}
        mock_llm.return_value = response
        result = await improve_code(code)
        assert result["language"] == "Java"


@pytest.mark.asyncio
async def test_html_example():
    code = "<div></div>"
    response = json.dumps({
        "language": "HTML",
        "optimized_code": "<div></div>",
        "improvements": ["No changes"],
        "complexity": {"time": "O(1)", "space": "O(1)"},
        "best_practices": ["Keep HTML semantic"]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        mock_detect.return_value = {"language": "HTML"}
        mock_llm.return_value = response
        result = await improve_code(code)
        assert result["language"] == "HTML"


@pytest.mark.asyncio
async def test_react_example():
    code = "function Comp() { return null }"
    response = json.dumps({
        "language": "JavaScript (React)",
        "optimized_code": "function Comp() { return null }",
        "improvements": ["No changes"],
        "complexity": {"time": "O(1)", "space": "O(1)"},
        "best_practices": ["Use functional components"]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        mock_detect.return_value = {"language": "JavaScript (React)"}
        mock_llm.return_value = response
        result = await improve_code(code)
        assert "React" in result["language"] or "javascript" in result["language"].lower()
