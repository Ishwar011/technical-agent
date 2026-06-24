import logging
import time
import uuid

from utils_llm import ask_llm

logger = logging.getLogger(__name__)


async def generate_sql(question, schema_context):
    # Generate request tracking ID
    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=generate_sql "
        f"request_started question='{question[:100]}...'"
    )

    try:
        prompt = f"""
    You are an expert PostgreSQL developer.

    Rules:
    1. Return SQL only
    2. Use only tables in schema
    3. Use only columns in schema
    4. Never invent columns

    Schema:
    {schema_context}

    Question:
    {question}
    """ 

        logger.info(
            f"request_id={request_id} "
            f"tool=generate_sql "
            f"tool_selected"
        )

        sql = await ask_llm(prompt)

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=generate_sql "
            f"request_completed "
            f"status=SUCCESS "
            f"execution_time={duration}s"
        )

        return {
            "sql": sql
        }

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=generate_sql "
            f"request_failed "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise