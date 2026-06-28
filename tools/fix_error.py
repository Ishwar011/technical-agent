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


# Backwards-compatible helper wrappers (tests import these names from this module)
def _remove_markdown(text: str) -> str:
    """Compatibility wrapper — remove markdown fences from text."""
    try:
        # call the shared function (named _remove_markdown_fences inside llm_parse)
        from tools.llm_parse import _remove_markdown_fences
        return _remove_markdown_fences(text)
    except Exception:
        if not text:
            return ""
        # Fallback simple removal similar to previous behavior
        txt = re.sub(r"```[a-zA-Z0-9_]*\\n?", "", text)
        txt = re.sub(r"\\n?```\\n?", "", txt)
        return txt.strip()


def _extract_json_substring(text: str) -> str:
    """Compatibility wrapper — extract JSON substring (first { to last })."""
    if not text:
        return ""
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return text
    return text[start:end+1]


# Using shared `parse_llm_json` from tools/llm_parse for consistent parsing.


async def fix_error(
    query: str,
    code: str
) -> Dict[str, Any]:
    """Fix programming errors in source code.
    
    Analyzes the supplied source code, identifies syntax and logical errors,
    generates corrected code, and explains all modifications.
    
    Args:
        query: Description of the error or context
        code: The source code containing errors
        
    Returns:
        Dictionary with language, corrected_code, changes, explanation, and best_practices
    """
    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(
        f"request_id={request_id} "
        f"tool=fix_error "
        f"request_started query='{query[:100]}...'"
    )

    try:
        # Detect programming language
        detected_language = "Unknown"
        try:
            detected = await detect_technology(code)
            detected_language = detected.get("language", "Unknown")
        except Exception as e:
            logger.warning(
                f"request_id={request_id} "
                f"detect_technology failed: {str(e)}"
            )

        logger.info(
            f"request_id={request_id} "
            f"tool=fix_error "
            f"detected_language={detected_language}"
        )

        # Build initial prompt
        prompt = (
            "You are an expert software engineer.\n\n"
            "Analyze and correct the following code.\n\n"
            "Tasks:\n"
            "- Detect programming language.\n"
            "- Detect syntax errors.\n"
            "- Detect logical errors.\n"
            "- Correct the code.\n"
            "- Preserve functionality.\n"
            "- Explain every change.\n"
            "- Suggest best practices.\n\n"
            "Error Context: " + query + "\n\n"
            "Source Code:\n" + code + "\n\n"
            "Return ONLY valid JSON.\n\n"
            "Do NOT include markdown.\n"
            "Do NOT include triple backticks.\n"
            "Do NOT write any text outside the JSON object.\n\n"
            "Return exactly this schema:\n\n"
            "{\n"
            '  "language": "...",\n'
            '  "corrected_code": "...",\n'
            '  "changes": [\n'
            '    "...",\n'
            '    "..."\n'
            "  ],\n"
            '  "explanation": "...",\n'
            '  "best_practices": [\n'
            '    "...",\n'
            '    "..."\n'
            "  ]\n"
            "}\n\n"
            "Return the JSON object and nothing else."
        )

        # First attempt
        logger.debug(f"request_id={request_id} Sending initial request to LLM")
        response = await ask_llm(prompt)
        
        # Log raw response
        response_length = len(response) if response else 0
        logger.info(
            f"request_id={request_id} "
            f"llm_response_length={response_length} "
            f"attempt=1"
        )
        logger.debug(
            f"request_id={request_id} "
            f"RAW_LLM_RESPONSE\n{response}"
        )

        # Attempt parsing
        parsed = None
        retry_needed = False
        
        try:
            parsed = parse_llm_json(response or "")
            logger.info(
                f"request_id={request_id} "
                f"json_parsing=SUCCESS "
                f"retry_needed=NO "
                f"attempt=1"
            )
        except ValueError as e:
            logger.warning(
                f"request_id={request_id} "
                f"json_parsing=FAILED "
                f"error='{str(e)}' "
                f"attempt=1"
            )
            retry_needed = True

        # Retry if first attempt failed
        if retry_needed:
            retry_prompt = f"""
            The previous response was not valid JSON.

            Correct this code again.

            Error Context:
            {query}

            Source Code:
            {code}

            Return ONLY valid JSON.

            Schema:

            {{
                "language":"",
                "corrected_code":"",
                "changes":[],
                "explanation":"",
                "best_practices":[]
            }}

            Do not use markdown.
            Do not use backticks.
            """
            
            logger.debug(f"request_id={request_id} Sending retry request to LLM")
            response = await ask_llm(retry_prompt)
            
            # Log retry response
            response_length = len(response) if response else 0
            logger.info(
                f"request_id={request_id} "
                f"llm_response_length={response_length} "
                f"attempt=2"
            )
            logger.debug(
                f"request_id={request_id} "
                f"RAW_LLM_RESPONSE_RETRY\n{response}"
            )
            
            try:
                parsed = parse_llm_json(response or "")
                logger.info(
                    f"request_id={request_id} "
                    f"json_parsing=SUCCESS "
                    f"retry_needed=YES "
                    f"attempt=2"
                )
            except ValueError as e:
                logger.error(
                    f"request_id={request_id} "
                    f"json_parsing=FAILED "
                    f"error='{str(e)}' "
                    f"retry_needed=YES "
                    f"attempt=2"
                )
                parsed = None

        # Extract fields or use fallback
        if parsed:
            language_out = parsed.get("language", detected_language)
            corrected_code_out = parsed.get("corrected_code", code)
            changes_out = parsed.get("changes", []) or []
            explanation_out = parsed.get("explanation", "")
            best_practices_out = parsed.get("best_practices", []) or []
            
            logger.info(
                f"request_id={request_id} "
                f"fallback_used=NO "
                f"changes_count={len(changes_out)}"
            )
        else:
            # Final fallback after retry also fails
            language_out = detected_language
            corrected_code_out = code

            changes_out = [
                "Automatic correction could not be generated because the AI response could not be parsed."
            ]

            explanation_out = (
                "The AI model did not return a valid JSON response after retry. "
                "Returning the original code."
            )

            best_practices_out = [
                "Review the code manually.",
                "Validate the syntax.",
                "Run the code in your development environment.",
                "Check compiler/interpreter error messages for additional details."
            ]

            logger.warning(
                f"request_id={request_id} "
                f"fallback_used=YES"
            )

        return {
            "language": language_out,
            "corrected_code": corrected_code_out,
            "changes": changes_out,
            "explanation": explanation_out,
            "best_practices": best_practices_out
        }

    except Exception as exc:
        duration = round(time.time() - start_time, 2)
        logger.error(
            f"request_id={request_id} "
            f"tool=fix_error "
            f"status=FAILED "
            f"execution_time={duration}s "
            f"error='{str(exc)}'"
        )
        raise
