import json
import logging
import re
import time
import uuid
from typing import Dict

from utils_llm import ask_llm

logger = logging.getLogger(__name__)

SUPPORTED_CATEGORIES = {
    "frontend",
    "backend",
    "mobile",
    "database",
    "devops",
    "aiml",
    "general_programming",
}


def _extract_json(text: str) -> str:
    """Try to extract the first JSON object from text."""
    # Remove markdown code fences
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    # Find first { ... }
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        return text[start:end+1]
    return text


def _normalize_category(cat: str) -> str:
    if not cat:
        return "general_programming"
    c = cat.strip().lower()
    # common mappings
    if c in SUPPORTED_CATEGORIES:
        return c
    if "front" in c:
        return "frontend"
    if "back" in c or "server" in c or "api" in c:
        return "backend"
    if c in ("ml", "ai", "machine learning", "deep learning") or "model" in c:
        return "aiml"
    if c in ("infra", "infrastructure", "terraform", "cloud", "aws", "gcp", "azure") or "devops" in c:
        return "devops"
    if c in ("mobile", "android", "ios", "react native", "flutter"):
        return "mobile"
    if c in ("db", "database", "sql", "nosql", "postgres", "mysql", "mongodb"):
        return "database"
    return "general_programming"


async def detect_technology(user_query: str) -> Dict[str, str]:
    """Identify language, framework, and category for a user query using the LLM.

    Returns a dict with keys: language, framework, category.
    """
    # Generate request tracking ID
    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=detect_technology "
        f"request_started query='{user_query}'"
    )

    try:
        if not user_query or not user_query.strip():
            logger.info(
                f"request_id={request_id} "
                f"tool=detect_technology "
                f"request_completed "
                f"status=SUCCESS "
                f"execution_time=0.0s (empty query)"
            )
            return {"language": "Unknown", "framework": "Unknown", "category": "general_programming"}

        prompt = (
            "You are an assistant that extracts the primary programming language, the main framework/tool, "
            "and the high-level category from a user's request. Allowed categories: frontend, backend, mobile, "
            "database, devops, aiml, general_programming.\n\n"
            "Return ONLY a JSON object (no surrounding text) with exactly three keys: \"language\", \"framework\", \"category\". "
            "Use short, human-friendly names, or \"Unknown\" if you cannot determine a field.\n\n"
            "Examples:\n"
            "User: Create a React login page using Tailwind\n"
            "Output: {\"language\": \"React\", \"framework\": \"Tailwind CSS\", \"category\": \"frontend\"}\n\n"
            "User: Generate Terraform code for AWS EC2\n"
            "Output: {\"language\": \"Terraform\", \"framework\": \"AWS\", \"category\": \"devops\"}\n\n"
            "Now analyze the following user request and return the JSON object.\n\n"
            f"User request: \"{user_query}\"\n"
        )

        logger.info(
            f"request_id={request_id} "
            f"tool=detect_technology "
            f"tool_selected"
        )

        try:
            raw = await ask_llm(prompt)
        except Exception as exc:
            duration = round(time.time() - start_time, 2)
            logger.error(
                f"request_id={request_id} "
                f"tool=detect_technology "
                f"request_failed "
                f"status=FAILED "
                f"execution_time={duration}s "
                f"error='{str(exc)}'"
            )
            return {"language": "Unknown", "framework": "Unknown", "category": "general_programming"}

        text = raw or ""
        json_text = _extract_json(text)

        language = "Unknown"
        framework = "Unknown"
        category = "general_programming"

        try:
            parsed = json.loads(json_text)
            if isinstance(parsed, dict):
                language = parsed.get("language", "Unknown") or "Unknown"
                framework = parsed.get("framework", "Unknown") or "Unknown"
                category = _normalize_category(parsed.get("category", ""))
        except Exception:
            # If JSON parsing fails, try to do some heuristic extraction
            logger.debug("JSON parse failed, attempting heuristics")
            # simple heuristics: split by lines and look for keywords
            lower = text.lower()
            # language/framework heuristics
            for kw in ("react", "vue", "angular", "svelte"):
                if kw in lower:
                    language = kw.capitalize()
                    break
            for kw in ("tailwind", "bootstrap", "material", "antd"):
                if kw in lower:
                    framework = kw.capitalize()
                    break
            # category heuristics
            for cat in SUPPORTED_CATEGORIES:
                if cat in lower:
                    category = cat
                    break
            category = _normalize_category(category)

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=detect_technology "
            f"request_completed "
            f"status=SUCCESS "
            f"language={language} "
            f"framework={framework} "
            f"category={category} "
            f"execution_time={duration}s"
        )

        return {"language": language, "framework": framework, "category": category}

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=detect_technology "
            f"request_failed "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise


if __name__ == "__main__":
    # quick manual test
    import asyncio

    async def _test():
        examples = [
            "Create a React login page using Tailwind",
            "Generate Terraform code for AWS EC2",
        ]
        for ex in examples:
            print(ex)
            out = await detect_technology(ex)
            print(out)

    asyncio.run(_test())
