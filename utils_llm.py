try:
    from dotenv import load_dotenv
except Exception:
    def load_dotenv():
        return None

import os

load_dotenv()

# Import groq lazily and defensively so unit tests can patch `ask_llm`
try:
    from groq import Groq
    _HAS_GROQ = True
except Exception:
    Groq = None  # type: ignore
    _HAS_GROQ = False


if _HAS_GROQ:
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    async def ask_llm(prompt: str):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return response.choices[0].message.content

else:
    async def ask_llm(prompt: str):
        raise RuntimeError("groq library not installed; install it to call the LLM or patch `ask_llm` in tests")