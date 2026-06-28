import json
import re
from typing import Any, Dict


class ParseError(ValueError):
    pass


def _remove_markdown_fences(text: str) -> str:
    """Remove only leading and trailing markdown code fences, preserve inner JSON.

    Examples of fences handled: ```json, ```python, ```
    Only strips the outermost opening and closing fences if present.
    """
    if not text:
        return text
    # Strip BOM and surrounding whitespace
    text = text.strip()

    # Remove a single leading fence like ```json or ```
    leading = re.match(r"^```[\w+-]*\s*\n", text)
    if leading:
        text = text[leading.end():]

    # Remove a single trailing fence like ```
    trailing = re.search(r"\n?```\s*$", text)
    if trailing:
        text = text[:trailing.start()]

    # Final trim to remove any leading/trailing newlines introduced by fences
    return text.strip()


def parse_llm_json(response: str) -> Dict[str, Any]:
    """Parse an LLM response and return a JSON object.

    Steps:
    - Remove outer markdown fences if present (but preserve JSON inside)
    - Trim whitespace
    - Find first '{' and last '}' and extract substring
    - Parse with json.loads

    Raises ParseError with descriptive messages on failure.
    """
    if response is None:
        raise ParseError("Empty response (None) from LLM")

    raw = response
    text = _remove_markdown_fences(raw)
    text = text.strip()

    if not text:
        raise ParseError("Empty or invalid response after stripping markdown")

    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise ParseError("Could not locate JSON object boundaries in LLM response")

    json_text = text[start:end + 1]

    try:
        return json.loads(json_text)
    except json.JSONDecodeError as e:
        # Provide context in error message
        snippet = json_text[:200].replace("\n", "\\n")
        raise ParseError(f"JSON decode error: {e.msg} at pos {e.pos}. snippet={snippet}")
