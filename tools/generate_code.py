# async def generate_code(task: str):

#     return {
#         "language": "python",
#         "code": f"# Code for: {task}",
#         "dependencies": [],
#         "explanation": "Generated placeholder code"
#     }

import json
import logging
import re
import time
import uuid
from typing import Dict, Any

from utils_llm import ask_llm
from tools.detect_technology import detect_technology

logger = logging.getLogger(__name__)


def _extract_json(text: str) -> str:
    # remove markdown code fences
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        return text[start:end+1]
    return text


async def generate_code(
    task: str,
    language: str = "Python"
) -> Dict[str, Any]:
    """Generate production-ready code for a user task.

    This function calls `detect_technology()` to infer language, framework, and category,
    then makes a single LLM call to produce a JSON object containing the code, dependencies,
    and an explanation.
    """
    # Generate request tracking IDs
    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=generate_code "
        f"request_started task='{task}'"
    )

    try:
        # Call detector
        try:
            detected = await detect_technology(task)
        except Exception:
            logger.exception("detect_technology failed; falling back to defaults")
            detected = {"language": language or "Unknown", "framework": "Unknown", "category": "general_programming"}

        # Prefer detected values; allow explicit override if caller provided a non-default language
        detected_language = (language.strip() if language and language.strip() and language.strip().lower() != "python" else detected.get("language", "Unknown"))
        detected_framework = detected.get("framework", "Unknown")
        detected_category = detected.get("category", "general_programming")

        logger.info(
            f"request_id={request_id} "
            f"tool=generate_code "
            f"tool_selected "
            f"category={detected_category} "
            f"language={detected_language} "
            f"framework={detected_framework}"
        )

        # Build a single prompt for code generation
        prompt = (
            "You are an expert software engineer.\n\n"
            "Task: Produce production-ready code for the user's request.\n\n"
            f"User request: {task}\n\n"
            "Instructions:\n"
            "1) Infer the technology stack from the user request. If the detected values are provided, prefer them.\n"
            "2) Generate complete, production-ready source code that fulfills the request.\n"
            "3) Follow best practices, include necessary imports, error handling, and comments.\n"
            "4) Provide a brief explanation and a list of dependencies.\n"
            "5) Return ONLY a JSON object with the exact keys: \"language\", \"framework\", \"category\", \"code\", \"dependencies\", \"explanation\".\n"
            "6) The \"code\" value should contain the full source code as a string.\n\n"
            "Detected values (use as guidance):\n"
            f"language: {detected_language}\n"
            f"framework: {detected_framework}\n"
            f"category: {detected_category}\n\n"
            "Return the JSON object and nothing else."
        )

        response = await ask_llm(prompt)

        # Try to extract JSON from the LLM response
        json_text = _extract_json(response or "")

        try:
            parsed = json.loads(json_text)
            # Ensure required keys exist
            language_out = parsed.get("language", detected_language)
            framework_out = parsed.get("framework", detected_framework)
            category_out = parsed.get("category", detected_category)
            code_out = parsed.get("code", "")
            deps_out = parsed.get("dependencies", []) or []
            explanation_out = parsed.get("explanation", "")
        except Exception:
            logger.exception("Failed to parse LLM JSON response; falling back")
            # Fallback: return detected values and raw response as code
            language_out = detected_language
            framework_out = detected_framework
            category_out = detected_category
            code_out = response or ""
            deps_out = []
            explanation_out = "LLM did not return valid JSON; raw response placed in `code`."

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=generate_code "
            f"request_completed "
            f"status=SUCCESS "
            f"category={category_out} "
            f"language={language_out} "
            f"framework={framework_out} "
            f"execution_time={duration}s"
        )

        return {
            "language": language_out,
            "framework": framework_out,
            "category": category_out,
            "code": code_out,
            "dependencies": deps_out,
            "explanation": explanation_out,
        }

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=generate_code "
            f"request_failed "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise