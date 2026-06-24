from agent import run_agent


async def technical_tool(query: str):

    result = await run_agent(query)

    return result