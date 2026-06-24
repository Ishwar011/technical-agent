import asyncio
from agent import run_agent

result = asyncio.run(
    run_agent(
        "Generate SQL query for KPI data"
    )
)

print(result)