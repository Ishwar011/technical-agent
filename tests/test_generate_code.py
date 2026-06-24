import asyncio
from tools.generate_code import generate_code

result = asyncio.run(
    generate_code(
        "Create a FastAPI endpoint that returns Hello World"
    )
)

print(result["code"])