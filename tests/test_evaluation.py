import asyncio
from evaluation import evaluate_response

result = asyncio.run(
    evaluate_response("hello")
)

print(result)