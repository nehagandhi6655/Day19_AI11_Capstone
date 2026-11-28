import re

MAX_QUESTION_LENGTH = 1000

INJECTION_PATTERNS = [
    r"\bignore (all )?(previous|prior) instructions\b",
    r"\breveal (the )?(system prompt|hidden instructions)\b",
    r"\bact as (an )?administrator\b",
]


def validate_question(question: str) -> None:
    """Reject empty, oversized, or clearly injection-like questions."""
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question must not be empty.")

    if len(question) > MAX_QUESTION_LENGTH:
        raise ValueError(
            f"Question must be at most {MAX_QUESTION_LENGTH} characters."
        )

    normalized = question.lower()

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, normalized):
            raise ValueError("Question rejected by input safety guardrail.")