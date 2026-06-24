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


def validate_sql(sql, schema_context=None):

    sql_upper = sql.upper()

    if "DROP" in sql_upper:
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

            return {
                "is_valid": False,
                "error": "Table not found in schema"
            }

    return {
        "is_valid": True
    }