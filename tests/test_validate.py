# from tools.validate_sql import validate_sql

# sql = "SELECT * FROM KPI"

# result = validate_sql(sql)

# print(result)


# from tools.validate_sql import validate_sql

# sql ="DROP TABLE KPI"

# result = validate_sql(sql)

# print(result)


# from tools.validate_sql import validate_sql

# sql = "DELETE FROM KPI"

# result = validate_sql(sql)

# print(result)


# from tools.validate_sql import validate_sql

# sql = """
# DELETE FROM KPI
# WHERE id = 1
# """

# result = validate_sql(sql)

# print(result)


# from tools.validate_sql import validate_sql

# schema = {
#     "KPI": [
#         "id",
#         "title"
#     ]
# }

# sql = "SELECT * FROM USERS"

# result = validate_sql(sql, schema)

# print(result)


from tools.validate_sql import validate_sql

schema = {
    "KPI": [
        "id",
        "title"
    ]
}

sql ="SELECT * FROM KPI"

result = validate_sql(sql, schema)

print(result)