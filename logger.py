# from datetime import datetime


# def log_query(query, tool):

#     with open("agent_logs.txt", "a") as file:

#         file.write(
#             f"{datetime.now()} | {tool} | {query}\n"
#         )



# from datetime import datetime

# def log_query(query, tool_used, status="SUCCESS"):

#     with open("agent_logs.txt", "a", encoding="utf-8") as file:

#         file.write(
#             f"{datetime.now()} | "
#             f"{tool_used} | "
#             f"{status} | "
#             f"{query}\n"
#         )

# from datetime import datetime

# def log_query(
#     query,
#     tool_used,
#     status="SUCCESS"
# ):

#     with open(
#         "agent_logs.txt",
#         "a",
#         encoding="utf-8"
#     ) as file:

#         file.write(
#             f"{datetime.now()} | "
#             f"{tool_used} | "
#             f"{status} | "
#             f"{query}\n"
#         )

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("agent_logs.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("technical_agent")