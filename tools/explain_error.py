# async def explain_error(error_message: str):

#     return {
#         "diagnosis": f"Detected error: {error_message}",
#         "root_cause": "Need deeper analysis",
#         "fix": "Check the code causing the error",
#         "prevention": "Add validation and testing"
#     }

from utils_llm import ask_llm


async def explain_error(error_message: str):

    prompt = f"""
    Analyze this programming error.

    Error:
    {error_message}

    Give:
    1. Diagnosis
    2. Root Cause
    3. Fix
    4. Prevention
    """

    result = await ask_llm(prompt)

    return {
        "analysis": result
    }