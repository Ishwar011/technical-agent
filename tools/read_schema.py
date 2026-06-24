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

import logging
import re
import time
import uuid

logger = logging.getLogger(__name__)

def read_schema(schema_path):

    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=read_schema "
        f"request_started schema_path='{schema_path}'"
    )

    try:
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

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=read_schema "
            f"request_completed "
            f"status=SUCCESS "
            f"execution_time={duration}s"
        )

        return models

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=read_schema "
            f"request_failed "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise