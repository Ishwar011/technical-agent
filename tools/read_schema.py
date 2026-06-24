# import re


# def read_schema(schema_path):

#     with open(schema_path, "r") as file:
#         content = file.read()

#     models = {}

#     matches = re.findall(
#         r"model\s+(\w+)\s*\{([^}]*)\}",
#         content,
#         re.DOTALL
#     )

#     for model_name, body in matches:

#         fields = []

#         for line in body.splitlines():

#             line = line.strip()

#             if not line:
#                 continue

#             field_name = line.split()[0]

#             fields.append(field_name)

#         models[model_name] = fields

#     return models



# import re

# def read_schema(schema_path):

#     with open(schema_path, "r") as file:
#         content = file.read()

#     print(content)

# import re

# def read_schema(schema_path):

#     with open(schema_path, "r") as file:
#         content = file.read()

#     matches = re.findall(
#         r"model\s+(\w+)\s*\{([^}]*)\}",
#         content,
#         re.DOTALL
#     )

#     print(matches)


# import re

# def read_schema(schema_path):

#     with open(schema_path, "r") as file:
#         content = file.read()

#     matches = re.findall(
#         r"model\s+(\w+)\s*\{([^}]*)\}",
#         content,
#         re.DOTALL
#     )

#     for model_name, body in matches:

#         print("Model:", model_name)




# import re

# def read_schema(schema_path):

#     with open(schema_path, "r") as file:
#         content = file.read()

#     matches = re.findall(
#         r"model\s+(\w+)\s*\{([^}]*)\}",
#         content,
#         re.DOTALL
#     )

#     for model_name, body in matches:

#         print("Model:", model_name)

#         for line in body.splitlines():

#             line = line.strip()

#             if line:

#                 print(line)


import re

def read_schema(schema_path):

    with open(schema_path, "r") as file:
        content = file.read()

    models = {}

    matches = re.findall(
        r"model\s+(\w+)\s*\{([^}]*)\}",
        content,
        re.DOTALL
    )

    for model_name, body in matches:

        fields = []

        for line in body.splitlines():

            line = line.strip()

            if not line:
                continue

            field_name = line.split()[0]

            fields.append(field_name)

        models[model_name] = fields

    return models