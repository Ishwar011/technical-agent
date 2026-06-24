# import asyncio
# from tools.explain_error import explain_error

# result = asyncio.run(
#     explain_error("TypeError: unsupported operand type")
# )

# print(result)

import asyncio
from tools.explain_error import explain_error

result = asyncio.run(
    explain_error(
        "TypeError: unsupported operand type(s)"
    )
)

print(result)

