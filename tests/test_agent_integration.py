import pytest
import json
from unittest.mock import AsyncMock, patch
from agent import run_agent
from evaluation import evaluate_response


@pytest.mark.asyncio
async def test_agent_fix_error_routing():
    """Test that agent correctly routes to fix_error."""
    
    query = "Fix this code"
    code = "def foo():\n    print(hello"
    
    mock_fix_response = {
        "language": "Python",
        "corrected_code": 'def foo():\n    print("hello")',
        "changes": ["Added quotes around hello"],
        "explanation": "Fixed the missing string quotes",
        "best_practices": ["Always quote strings"]
    }
    
    with patch('agent.fix_error', new_callable=AsyncMock) as mock_fix, \
         patch('agent.evaluate_response', new_callable=AsyncMock) as mock_eval:
        
        mock_fix.return_value = mock_fix_response
        mock_eval.return_value = {"score": 0.95, "feedback": "Good fix"}
        
        result = await run_agent(query, code)
        
        assert result["tool_used"] == "fix_error"
        assert "result" in result
        assert result["result"]["language"] == "Python"
        mock_fix.assert_called_once()


@pytest.mark.asyncio
async def test_agent_improve_code_routing():
    """Test that agent correctly routes to improve_code."""
    
    query = "Improve this code"
    code = "def foo(x):\n    if x > 0:\n        return x\n    else:\n        return 0"
    
    mock_improve_response = {
        "language": "Python",
        "optimized_code": "def foo(x):\n    return max(x, 0)",
        "improvements": ["Reduced from 4 lines to 1 line"],
        "complexity": "High → Low",
        "best_practices": ["Use built-in functions"]
    }
    
    with patch('agent.improve_code', new_callable=AsyncMock) as mock_improve, \
         patch('agent.evaluate_response', new_callable=AsyncMock) as mock_eval:
        
        mock_improve.return_value = mock_improve_response
        mock_eval.return_value = {"score": 0.95, "feedback": "Good improvement"}
        
        result = await run_agent(query, code)
        
        assert result["tool_used"] == "improve_code"
        assert "result" in result
        mock_improve.assert_called_once()


@pytest.mark.asyncio
async def test_agent_explain_error_routing():
    """Test that agent correctly routes to explain_error."""
    
    query = "What is this error: IndexError: list index out of range"
    code = None
    
    mock_explain_response = {
        "analysis": "This error occurs when trying to access an index that doesn't exist"
    }
    
    with patch('agent.explain_error', new_callable=AsyncMock) as mock_explain, \
         patch('agent.evaluate_response', new_callable=AsyncMock) as mock_eval:
        
        mock_explain.return_value = mock_explain_response
        mock_eval.return_value = {"score": 0.95, "feedback": "Good explanation"}
        
        result = await run_agent(query, code)
        
        assert result["tool_used"] == "explain_error"
        assert "result" in result
        mock_explain.assert_called_once()


@pytest.mark.asyncio
async def test_agent_generate_sql_routing():
    """Test that agent correctly routes to generate_sql."""
    
    query = "Write a SQL query to get all users"
    code = None
    
    mock_sql_response = {
        "sql": "SELECT * FROM users",
        "explanation": "Fetches all columns from users table"
    }
    
    with patch('agent.generate_sql', new_callable=AsyncMock) as mock_sql, \
         patch('agent.validate_sql') as mock_validate, \
         patch('agent.evaluate_response', new_callable=AsyncMock) as mock_eval:
        
        mock_sql.return_value = mock_sql_response
        mock_validate.return_value = {"valid": True}
        mock_eval.return_value = {"score": 0.95, "feedback": "Valid SQL"}
        
        result = await run_agent(query, code)
        
        assert result["tool_used"] == "generate_sql"
        assert "sql" in result
        mock_sql.assert_called_once()


@pytest.mark.asyncio
async def test_agent_generate_code_routing():
    """Test that agent correctly routes to generate_code."""
    
    query = "Create a Python function to calculate factorial"
    code = None
    
    mock_code_response = {
        "language": "Python",
        "code": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)",
        "dependencies": [],
        "explanation": "Recursive factorial function",
        "category": "general_programming",
        "framework": "Unknown"
    }
    
    with patch('agent.generate_code', new_callable=AsyncMock) as mock_code, \
         patch('agent.evaluate_response', new_callable=AsyncMock) as mock_eval:
        
        mock_code.return_value = mock_code_response
        mock_eval.return_value = {"score": 0.95, "feedback": "Good code"}
        
        result = await run_agent(query, code)
        
        assert result["tool_used"] == "generate_code"
        assert "result" in result
        mock_code.assert_called_once()


@pytest.mark.asyncio
async def test_evaluation_fix_error_response():
    """Test that evaluation correctly evaluates fix_error response."""
    
    response = {
        "language": "Python",
        "corrected_code": "def foo():\n    pass",
        "changes": ["Fixed syntax error"],
        "explanation": "Fixed the missing colon",
        "best_practices": ["Always include colons after function definitions"]
    }
    
    result = await evaluate_response(response)
    
    assert "score" in result
    assert result["score"] > 0
    assert "feedback" in result


@pytest.mark.asyncio
async def test_evaluation_improve_code_response():
    """Test that evaluation correctly evaluates improve_code response."""
    
    response = {
        "language": "Python",
        "optimized_code": "def foo(x):\n    return x * 2",
        "improvements": ["Reduced complexity"],
        "complexity": "High → Low",
        "best_practices": ["Use functional approach"]
    }
    
    result = await evaluate_response(response)
    
    assert "score" in result
    assert result["score"] > 0
    assert "feedback" in result


@pytest.mark.asyncio
async def test_agent_without_code_for_fix_error():
    """Test that agent falls back to generate_code when fix_error keywords but no code."""
    
    query = "Fix this code for me"
    code = None
    
    mock_code_response = {
        "language": "Python",
        "code": "def example():\n    pass",
        "dependencies": [],
        "explanation": "Generated example function",
        "category": "general_programming",
        "framework": "Unknown"
    }
    
    with patch('agent.generate_code', new_callable=AsyncMock) as mock_code, \
         patch('agent.evaluate_response', new_callable=AsyncMock) as mock_eval:
        
        mock_code.return_value = mock_code_response
        mock_eval.return_value = {"score": 0.95, "feedback": "Good code"}
        
        result = await run_agent(query, code)
        
        # Should fall through to generate_code since no code was provided
        assert result["tool_used"] == "generate_code"


@pytest.mark.asyncio  
async def test_agent_routing_priority():
    """Test that fix_error has higher priority than explain_error."""
    
    query = "Correct this error in the code"
    code = "def foo():\n    print(hello"
    
    mock_fix_response = {
        "language": "Python",
        "corrected_code": 'def foo():\n    print("hello")',
        "changes": ["Added quotes"],
        "explanation": "Fixed quotes",
        "best_practices": ["Quote strings"]
    }
    
    with patch('agent.fix_error', new_callable=AsyncMock) as mock_fix, \
         patch('agent.evaluate_response', new_callable=AsyncMock) as mock_eval:
        
        mock_fix.return_value = mock_fix_response
        mock_eval.return_value = {"score": 0.95, "feedback": "Good"}
        
        result = await run_agent(query, code)
        
        # Should use fix_error instead of explain_error
        assert result["tool_used"] == "fix_error"
        mock_fix.assert_called_once()
