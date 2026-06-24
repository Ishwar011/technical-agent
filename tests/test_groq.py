import asyncio
from utils_llm import ask_llm

result = asyncio.run(
    ask_llm("Say hello in one sentence")
)

print(result)