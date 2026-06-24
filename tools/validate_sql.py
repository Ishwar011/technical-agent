# def validate_sql(sql):

#     return {
#         "is_valid": True
#     }


# def validate_sql(sql):

#     dangerous_keywords = [
#         "DROP",
#         "TRUNCATE"
#     ]

#     for keyword in dangerous_keywords:

#         if keyword in sql.upper():

#             return {
#                 "is_valid": False,
#                 "error": f"Dangerous keyword found: {keyword}"
#             }

#     return {
#         "is_valid": True
#     }



# def validate_sql(sql):

#     sql_upper = sql.upper()

#     if "DROP" in sql_upper:
#         return {
#             "is_valid": False,
#             "error": "DROP statement not allowed"
#         }

#     if "TRUNCATE" in sql_upper:
#         return {
#             "is_valid": False,
#             "error": "TRUNCATE statement not allowed"
#         }

#     if "DELETE" in sql_upper and "WHERE" not in sql_upper:
#         return {
#             "is_valid": False,
#             "error": "DELETE without WHERE is dangerous"
#         }

#     return {
#         "is_valid": True
#     }


import logging
import time
import uuid

logger = logging.getLogger(__name__)


def validate_sql(sql, schema_context=None):

    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=validate_sql "
        f"request_started sql='{sql[:100]}...'"
    )

    try:
        sql_upper = sql.upper()

        if "DROP" in sql_upper:
            logger.warning(
                f"request_id={request_id} "
                f"tool=validate_sql "
                f"validation_failed reason=DROP_STATEMENT"
            )
            return {
                "is_valid": False,
                "error": "DROP statement not allowed"
            }

        if schema_context:

            found_table = False

            for table in schema_context.keys():

                if table.upper() in sql_upper:

                    found_table = True

            if not found_table:

                logger.warning(
                    f"request_id={request_id} "
                    f"tool=validate_sql "
                    f"validation_failed reason=TABLE_NOT_FOUND"
                )

                return {
                    "is_valid": False,
                    "error": "Table not found in schema"
                }

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=validate_sql "
            f"request_completed "
            f"status=SUCCESS "
            f"execution_time={duration}s"
        )

        return {
            "is_valid": True
        }

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=validate_sql "
            f"request_failed "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise