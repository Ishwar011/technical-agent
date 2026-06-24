# async def explain_error(error_message: str):

#     return {
#         "diagnosis": f"Detected error: {error_message}",
#         "root_cause": "Need deeper analysis",
#         "fix": "Check the code causing the error",
#         "prevention": "Add validation and testing"
#     }

import logging
import time
import uuid

from utils_llm import ask_llm

logger = logging.getLogger(__name__)


async def explain_error(error_message: str):
    # Generate request tracking ID
    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=explain_error "
        f"request_started error='{error_message[:100]}...'"
    )

    try:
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

        logger.info(
            f"request_id={request_id} "
            f"tool=explain_error "
            f"tool_selected"
        )

        result = await ask_llm(prompt)

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=explain_error "
            f"request_completed "
            f"status=SUCCESS "
            f"execution_time={duration}s"
        )

        return {
            "analysis": result
        }

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=explain_error "
            f"request_failed "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise