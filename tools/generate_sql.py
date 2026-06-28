import logging
import time
import uuid

from utils_llm import ask_llm
from tools.llm_parse import parse_llm_json, ParseError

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
    1. Return ONLY valid JSON and nothing else.
    2. The JSON must have a single key: "sql" with the SQL string as its value.
    3. Use only tables and columns from the provided schema.
    4. Never invent columns.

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

        try:
            response = await ask_llm(prompt)
        except Exception as e:
            logger.warning(f"request_id={request_id} ask_llm failed: {e}; falling back to empty response")
            response = ""

        logger.info("RAW LLM RESPONSE")
        logger.info(response)

        parsed = None
        try:
            parsed = parse_llm_json(response or "")
        except ParseError:
            logger.warning("Initial LLM response failed JSON parse; retrying once")
            retry_prompt = f"""
            The previous response was not valid JSON.

            Question:
            {question}

            Schema:
            {schema_context}

            Return ONLY valid JSON.

            Schema:

            {{
                "sql":""
            }}

            Do not use markdown.
            Do not use backticks.
            """
            try:
                response_retry = await ask_llm(retry_prompt)
            except Exception as e:
                logger.warning(f"request_id={request_id} ask_llm retry failed: {e}; giving up")
                response_retry = ""

            logger.info("RAW LLM RESPONSE (RETRY)")
            logger.info(response_retry)
            try:
                parsed = parse_llm_json(response_retry or "")
            except ParseError:
                logger.exception("Failed to parse LLM response after retry; falling back to raw text")

        if parsed and isinstance(parsed, dict) and "sql" in parsed:
            sql_out = parsed.get("sql")
        else:
            sql_out = response or ""

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=generate_sql "
            f"request_completed "
            f"status=SUCCESS "
            f"execution_time={duration}s"
        )

        return {
            "sql": sql_out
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