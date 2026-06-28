async def evaluate_response(response):
    """Evaluate response quality with detailed metrics.
    
    Handles evaluation for all tool types:
    - generate_code
    - generate_sql
    - explain_error
    - fix_error
    - improve_code
    - read_schema
    """
    score = 0.95
    feedback = "Response generated successfully"
    
    # Enhanced evaluation based on response type
    if isinstance(response, dict):
        # Check for code-related fields
        if "corrected_code" in response:
            # fix_error response
            score = _evaluate_fix_error(response)
            feedback = "Code fix evaluation complete"
        elif "optimized_code" in response:
            # improve_code response
            score = _evaluate_improve_code(response)
            feedback = "Code improvement evaluation complete"
        elif "code" in response and "dependencies" in response:
            # generate_code response
            score = _evaluate_generated_code(response)
            feedback = "Generated code evaluation complete"
        elif "sql" in response:
            # generate_sql response
            score = _evaluate_sql(response)
            feedback = "SQL generation evaluation complete"
        elif "analysis" in response:
            # explain_error response
            score = _evaluate_explanation(response)
            feedback = "Error analysis evaluation complete"

    return {
        "score": score,
        "feedback": feedback
    }


def _evaluate_fix_error(response: dict) -> float:
    """Evaluate fix_error response quality."""
    score = 0.85
    
    # Check for corrected code
    if response.get("corrected_code"):
        score += 0.05
    
    # Check for changes explanation
    if response.get("changes") and len(response["changes"]) > 0:
        score += 0.05
    
    # Check for explanation
    if response.get("explanation") and len(response["explanation"]) > 20:
        score += 0.03
    
    # Check for best practices
    if response.get("best_practices") and len(response["best_practices"]) > 0:
        score += 0.02
    
    return min(score, 1.0)


def _evaluate_improve_code(response: dict) -> float:
    """Evaluate improve_code response quality."""
    score = 0.85
    
    # Check for optimized code
    if response.get("optimized_code"):
        score += 0.05
    
    # Check for improvements list
    if response.get("improvements") and len(response["improvements"]) > 0:
        score += 0.05
    
    # Check for complexity analysis
    if response.get("complexity") and response["complexity"] != "Not analyzed":
        score += 0.03
    
    # Check for best practices
    if response.get("best_practices") and len(response["best_practices"]) > 0:
        score += 0.02
    
    return min(score, 1.0)


def _evaluate_generated_code(response: dict) -> float:
    """Evaluate generate_code response quality."""
    score = 0.85
    
    if response.get("code"):
        score += 0.05
    if response.get("dependencies"):
        score += 0.05
    if response.get("explanation"):
        score += 0.03
    if response.get("framework") and response["framework"] != "Unknown":
        score += 0.02
    
    return min(score, 1.0)


def _evaluate_sql(response: dict) -> float:
    """Evaluate generate_sql response quality."""
    score = 0.85
    
    if response.get("sql"):
        score += 0.08
    if response.get("explanation"):
        score += 0.05
    if response.get("tables"):
        score += 0.02
    
    return min(score, 1.0)


def _evaluate_explanation(response: dict) -> float:
    """Evaluate explain_error response quality."""
    score = 0.85
    
    if response.get("analysis"):
        score += 0.08
    if len(str(response.get("analysis", ""))) > 50:
        score += 0.05
    if response.get("diagnosis"):
        score += 0.02
    
    return min(score, 1.0)