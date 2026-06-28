# from tools.explain_error import explain_error
# from tools.generate_code import generate_code
# from tools.generate_sql import generate_sql
# from tools.validate_sql import validate_sql

# async def run_agent(query):

#     query_lower = query.lower()

#     if "error" in query_lower:
#         return await explain_error(query)

#     elif "sql" in query_lower:

#         schema = {
#             "KPI": [
#                 "id",
#                 "title",
#                 "progressPercent"
#             ]
#         }

#         sql_result = await generate_sql(
#             query,
#             schema
#         )

#         validation = validate_sql(
#             sql_result["sql"],
#             schema
#         )

#         return {
#             "sql": sql_result,
#             "validation": validation
#         }

#     else:
#         return await generate_code(query)





# from tools.explain_error import explain_error
# from tools.generate_code import generate_code
# from tools.generate_sql import generate_sql
# from tools.validate_sql import validate_sql



# async def run_agent(query: str):

#     query_lower = query.lower()

#     # Error Detection
#     if any(word in query_lower for word in ["error", "exception", "traceback"]):

#         return {
#             "tool_used": "explain_error",
#             "result": await explain_error(query)
#         }

#     # SQL Detection
#     elif any(word in query_lower for word in ["sql", "database", "query"]):

#         schema = {
#             "KPI": [
#                 "id",
#                 "title",
#                 "progressPercent"
#             ]
#         }

#         sql_result = await generate_sql(
#             query,
#             schema
#         )

#         validation = validate_sql(
#             sql_result["sql"],
#             schema
#         )

#         return {
#             "tool_used": "generate_sql",
#             "sql": sql_result,
#             "validation": validation
#         }

#     # Code Generation
#     else:

#         return {
#             "tool_used": "generate_code",
#             "result": await generate_code(query)
#         }


from tools.explain_error import explain_error
from tools.generate_code import generate_code
from tools.generate_sql import generate_sql
from tools.validate_sql import validate_sql
from tools.read_schema import read_schema
from tools.fix_error import fix_error
from tools.improve_code import improve_code

from evaluation import evaluate_response
from logger import logger

import time
import uuid


async def run_agent(query: str, code: str = None):

    start_time = time.time()

    request_id = str(uuid.uuid4())

    session_id = str(uuid.uuid4())

    logger.info(
        f"request_id={request_id} "
        f"session_id={session_id} "
        f"request_started query='{query}'"
    )

    try:

        query_lower = query.lower()

        # Fix Error Detection
        if any(word in query_lower for word in ["correct", "fix this", "fix the"]) and code:

            result = await fix_error(query, code)

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool_selected=fix_error "
                f"language={result.get('language', 'Unknown')}"
            )

            evaluation = await evaluate_response(result)

            duration = round(
                time.time() - start_time,
                2
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool=fix_error "
                f"language={result.get('language', 'Unknown')} "
                f"status=SUCCESS "
                f"execution_time={duration}s"
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"request_completed"
            )

            return {
                "tool_used": "fix_error",
                "result": result,
                "evaluation": evaluation
            }

        # Improve Code Detection
        elif any(word in query_lower for word in ["improve", "optimize", "refactor"]) and code:

            result = await improve_code(code)

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool_selected=improve_code "
                f"language={result.get('language', 'Unknown')}"
            )

            evaluation = await evaluate_response(result)

            duration = round(
                time.time() - start_time,
                2
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool=improve_code "
                f"language={result.get('language', 'Unknown')} "
                f"status=SUCCESS "
                f"execution_time={duration}s"
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"request_completed"
            )

            return {
                "tool_used": "improve_code",
                "result": result,
                "evaluation": evaluation
            }

        # Error Detection
        elif any(word in query_lower for word in ["error", "exception", "traceback"]):

            result = await explain_error(query)

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool_selected=explain_error"
            )

            evaluation = await evaluate_response(result)

            duration = round(
                time.time() - start_time,
                2
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool=explain_error "
                f"status=SUCCESS "
                f"execution_time={duration}s"
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"request_completed"
            )

            return {
                "tool_used": "explain_error",
                "result": result,
                "evaluation": evaluation
            }

        # Schema Detection
        elif "schema" in query_lower:

            schema = read_schema(
                "sample.prisma"
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"request_completed"
            )

            return {
                "tool_used": "read_schema",
                "schema": schema
            }

        # SQL Detection
        elif any(word in query_lower for word in ["sql", "database", "query"]):

            schema = {
                "KPI": [
                    "id",
                    "title",
                    "progressPercent"
                ]
            }

            sql_result = await generate_sql(
                query,
                schema
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool_selected=generate_sql"
            )

            validation = validate_sql(
                sql_result["sql"],
                schema
            )

            evaluation = await evaluate_response(
                sql_result
            )

            duration = round(
                time.time() - start_time,
                2
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool=generate_sql "
                f"status=SUCCESS "
                f"execution_time={duration}s"
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"request_completed"
            )

            return {
                "tool_used": "generate_sql",
                "sql": sql_result,
                "validation": validation,
                "evaluation": evaluation
            }

        # Code Generation
        else:

            result = await generate_code(
                query,
                "Python"
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool_selected=generate_code "
                f"category={result.get('category', 'Unknown')} "
                f"language={result.get('language', 'Unknown')} "
                f"framework={result.get('framework', 'Unknown')}"
            )

            evaluation = await evaluate_response(
                result
            )

            duration = round(
                time.time() - start_time,
                2
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"tool=generate_code "
                f"category={result.get('category', 'Unknown')} "
                f"language={result.get('language', 'Unknown')} "
                f"framework={result.get('framework', 'Unknown')} "
                f"status=SUCCESS "
                f"execution_time={duration}s"
            )

            logger.info(
                f"request_id={request_id} "
                f"session_id={session_id} "
                f"request_completed"
            )

            return {
                "tool_used": "generate_code",
                "result": result,
                "evaluation": evaluation
            }

    except Exception as e:

        logger.error(
            f"request_id={request_id} "
            f"session_id={session_id} "
            f"status=FAILED "
            f"query='{query}' "
            f"error='{str(e)}'"
        )

        return {
            "status": "failed",
            "error": str(e)
        }