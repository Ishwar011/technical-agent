import json
import logging
import re
import time
import uuid
from typing import Dict, Any

from utils_llm import ask_llm
from tools.detect_technology import detect_technology
from tools.llm_parse import parse_llm_json, ParseError

logger = logging.getLogger(__name__)


# legacy helper removed; using reusable parse_llm_json from tools.llm_parse


async def improve_code(code: str) -> Dict[str, Any]:
    """Improve and optimize source code.
    
    Refactors code, improves naming, formatting, reduces complexity,
    suggests optimizations, and explains all improvements.
    
    Args:
        code: The source code to improve
        
    Returns:
        Dictionary with language, optimized_code, improvements, complexity, and best_practices
    """
    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=improve_code "
        f"request_started"
    )

    try:
        # Detect programming language
        try:
            detected = await detect_technology(code)
            detected_language = detected.get("language", "Unknown")
        except Exception:
            logger.exception("detect_technology failed in improve_code")
            detected_language = "Unknown"

        logger.info(
            f"request_id={request_id} "
            f"tool=improve_code "
            f"tool_selected "
            f"language={detected_language}"
        )

        # Build a stronger prompt that enforces JSON-only output.
        prompt = (
            "You are a Senior Software Architect.\n\n"
            "Improve the following source code. Preserve functionality.\n\n"
            "Return ONLY valid JSON.\n"
            "Do NOT return markdown.\n"
            "Do NOT return code fences.\n"
            "Do NOT explain anything outside JSON.\n\n"
            "Return exactly this schema:\n"
            "{\n"
            '  "language":"...",\n'
            '  "optimized_code":"...",\n'
            '  "improvements":["...","..."],\n'
            '  "complexity":{ "time":"...", "space":"..." },\n'
            '  "best_practices":["...","..."]\n'
            "}\n\n"
            f"Source Code:\n{code}\n\n"
        )

        # First LLM call
        response = await ask_llm(prompt)
        logger.info("RAW LLM RESPONSE")
        logger.info(response)

        parsed = None
        try:
            parsed = parse_llm_json(response or "")
        except ParseError:
            # Retry once with a minimal strict prompt
            retry_prompt = f"""
            The previous response was not valid JSON.

            Improve this source code again.

            Source Code:

            {code}

            Return ONLY valid JSON.

            Schema:

            {{
                "language":"",
                "optimized_code":"",
                "improvements":[],
                "complexity":{{
                    "time":"",
                    "space":""
                }},
                "best_practices":[]
            }}

            Do not use markdown.
            Do not use backticks.
            """
            logger.info("LLM response failed JSON parse, retrying once with stricter prompt")
            response_retry = await ask_llm(retry_prompt)
            logger.info("RAW LLM RESPONSE (RETRY)")
            logger.info(response_retry)
            try:
                parsed = parse_llm_json(response_retry or "")
            except ParseError:
                logger.exception("Failed to parse LLM response after retry; returning fallback")

        if parsed:
            language_out = parsed.get("language", detected_language)
            optimized_code_out = parsed.get("optimized_code", code) or code
            improvements_out = parsed.get("improvements") or []
            complexity_parsed = parsed.get("complexity")
            best_practices_out = parsed.get("best_practices") or []
        else:
            language_out = detected_language
            optimized_code_out = code
            improvements_out = []
            complexity_parsed = None
            best_practices_out = []

        # Normalize complexity to a dict {time, space}
        if isinstance(complexity_parsed, dict):

            complexity_out = {
                "time": complexity_parsed.get("time", "Not determined"),
                "space": complexity_parsed.get("space", "Not determined")
            }

        elif isinstance(complexity_parsed, str):

            # Try extracting Big-O notation if present
            time_match = re.search(r"O\([^)]+\)", complexity_parsed)

            if time_match:

                complexity_out = {
                    "time": time_match.group(0),
                    "space": "Not determined"
                }

            else:

                complexity_out = {
                    "time": "Not determined",
                    "space": "Not determined"
                }

        else:

            complexity_out = {
                "time": "Not determined",
                "space": "Not determined"
            }

        # Ensure best_practices is not empty
        if not best_practices_out:
            best_practices_out = [
                "Follow language formatting conventions.",
                "Keep methods short and readable.",
                "Use meaningful variable names.",
                "Maintain consistent indentation."
            ]

        # Ensure improvements is not empty
        if not improvements_out:
            # If optimized code differs, assume formatting improvements
            if optimized_code_out and optimized_code_out.strip() != code.strip():
                improvements_out = ["Formatting and readability improvements."]
            else:
                improvements_out = ["No functional optimization was required."]

        duration = round(time.time() - start_time, 2)

        logger.info(
            f"request_id={request_id} "
            f"tool=improve_code "
            f"request_completed "
            f"status=SUCCESS "
            f"language={language_out} "
            f"execution_time={duration}s"
        )

        return {
            "language": language_out,
            "optimized_code": optimized_code_out,
            "improvements": improvements_out,
            "complexity": complexity_out,
            "best_practices": best_practices_out
        }

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=improve_code "
            f"request_failed "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise
