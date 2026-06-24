# import sys
# import os

# sys.path.append(
#     os.path.dirname(
#         os.path.dirname(
#             os.path.abspath(__file__)
#         )
#     )
# )

import asyncio

from tools.technical_tool import technical_tool


result = asyncio.run(
    technical_tool(
        "Create FastAPI login endpoint"
    )
)

print(result)