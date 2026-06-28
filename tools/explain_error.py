# async def explain_error(error_message: str):

#     return {
#         "diagnosis": f"Detected error: {error_message}",
#         "root_cause": "Need deeper analysis",
#         "fix": "Check the code causing the error",
#         "prevention": "Add validation and testing"
#     }

# import logging
# import time
# import uuid

# from utils_llm import ask_llm

# logger = logging.getLogger(__name__)


# async def explain_error(error_message: str):
#     # Generate request tracking ID
#     request_id = str(uuid.uuid4())
#     start_time = time.time()

#     logger.info(
#         f"request_id={request_id} "
#         f"tool=explain_error "
#         f"request_started error='{error_message[:100]}...'"
#     )

#     try:
#         prompt = f"""
#     Analyze this programming error.

#     Error:
#     {error_message}

#     Give:
#     1. Diagnosis
#     2. Root Cause
#     3. Fix
#     4. Prevention
#     """

#         logger.info(
#             f"request_id={request_id} "
#             f"tool=explain_error "
#             f"tool_selected"
#         )

#         result = await ask_llm(prompt)

#         duration = round(time.time() - start_time, 2)

#         logger.info(
#             f"request_id={request_id} "
#             f"tool=explain_error "
#             f"request_completed "
#             f"status=SUCCESS "
#             f"execution_time={duration}s"
#         )

#         return {
#             "analysis": result
#         }

#     except Exception as exc:
#         duration = round(time.time() - start_time, 2)
#         logger.error(
#             f"request_id={request_id} "
#             f"tool=explain_error "
#             f"request_failed "
#             f"status=FAILED "
#             f"execution_time={duration}s "
#             f"error='{str(exc)}'"
#         )
#         raise


import logging
import time
import uuid
from typing import Dict, Any

from utils_llm import ask_llm
from tools.llm_parse import parse_llm_json, ParseError

logger = logging.getLogger(__name__)


async def explain_error(query: str) -> Dict[str, Any]:
    """
    Analyze a programming error and provide its diagnosis, root cause,
    solution, and prevention tips.
    """

    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=explain_error "
        f"request_started"
    )

    try:

        prompt = f"""
You are a Senior Software Engineer and Debugging Expert.

Analyze the following programming error.

Error:

{query}

Tasks:

1. Identify the error.
2. Explain why it occurs.
3. Explain the root cause.
4. Explain how to fix it.
5. Provide corrected example code if applicable.
6. Suggest best practices to avoid this error.

Return ONLY valid JSON.

Do NOT use markdown.

Do NOT use triple backticks.

Return exactly this schema:

{{
    "analysis": {{
        "error_type": "...",
        "diagnosis": "...",
        "root_cause": "...",
        "solution": "...",
        "example_code": "...",
        "prevention": [
            "...",
            "..."
        ]
    }}
}}

Return nothing except JSON.
"""

        logger.info(
            f"request_id={request_id} "
            f"tool=explain_error "
            f"tool_selected"
        )

        response = await ask_llm(prompt)

        logger.info("RAW LLM RESPONSE")
        logger.info(response)

        parsed = None

        try:
            parsed = parse_llm_json(response or "")

        except ParseError:

            logger.warning(
                "Initial LLM response failed JSON parsing. Retrying..."
            )

            retry_prompt = f"""
The previous response was not valid JSON.

Analyze this programming error again.

Error:

{query}

Return ONLY valid JSON.

Schema:

{{
    "analysis": {{
        "error_type": "...",
        "diagnosis": "...",
        "root_cause": "...",
        "solution": "...",
        "example_code": "...",
        "prevention": [
            "...",
            "..."
        ]
    }}
}}

Do NOT use markdown.

Do NOT use code fences.

Do NOT include any explanation outside JSON.
"""

            response_retry = await ask_llm(retry_prompt)

            logger.info("RAW LLM RESPONSE (RETRY)")
            logger.info(response_retry)

            try:

                parsed = parse_llm_json(response_retry or "")

            except ParseError:

                logger.exception(
                    "Failed to parse explain_error response after retry."
                )

        if parsed:

            analysis = parsed.get("analysis", {})

            if not analysis.get("prevention"):

                analysis["prevention"] = [
                    "Read the language documentation carefully.",
                    "Validate input before processing.",
                    "Use proper exception handling.",
                    "Write unit tests for edge cases."
                ]

        else:

            analysis = {
                "error_type": "Unknown",
                "diagnosis": "Unable to analyze the error.",
                "root_cause": "The LLM did not return valid JSON.",
                "solution": "Please retry with more context.",
                "example_code": "",
                "prevention": [
                    "Check the complete error message.",
                    "Provide the relevant source code."
                ]
            }

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=explain_error "
            f"status=SUCCESS "
            f"execution_time={duration}s"
        )

        return {
            "analysis": analysis
        }

    except Exception as exc:

        duration = round(time.time() - start_time, 2)

        logger.error(
            f"request_id={request_id} "
            f"tool=explain_error "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )

        raise