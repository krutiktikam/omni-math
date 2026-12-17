"""Whole-word language detection. Substring matching sent 'lists' to JavaScript ('ts')."""
import re

_PY = re.compile(r"\b(python|py)\b", re.IGNORECASE)
_JS = re.compile(r"\b(javascript|typescript|js|ts)\b", re.IGNORECASE)


def detect_language(prompt: str) -> str:
    """An explicit 'python' wins. TypeScript maps to javascript, as in the old code."""
    if _PY.search(prompt):
        return "python"
    if _JS.search(prompt):
        return "javascript"
    return "python"