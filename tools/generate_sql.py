from utils_llm import ask_llm


async def generate_sql(question, schema_context):

    prompt = f"""
    You are an expert PostgreSQL developer.

    Rules:
    1. Return SQL only
    2. Use only tables in schema
    3. Use only columns in schema
    4. Never invent columns

    Schema:
    {schema_context}

    Question:
    {question}
    """ 

    sql = await ask_llm(prompt)

    return {
        "sql": sql
    }