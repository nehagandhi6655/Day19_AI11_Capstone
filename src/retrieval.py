import re
from dataclasses import dataclass

from src.ingestion import PolicyDocument, load_policy_documents


@dataclass(frozen=True)
class RetrievedPassage:
    text: str
    source: str
    score: int


STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "how", "i", "if", "in", "is", "it", "of", "on", "or", "should",
    "the", "their", "they", "to", "what", "when", "where", "who",
    "with", "do", "does", "employees", "employee",
}


WORD_FORMS = {
    "lose": "lost",
    "loses": "lost",
    "losing": "lost",
    "device": "device",
    "devices": "device",
}


def tokenize(text: str) -> set[str]:
    """Normalize a few common word forms and remove low-value terms."""
    tokens = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

    return {
        WORD_FORMS.get(token, token)
        for token in tokens
        if len(token) > 1 and token not in STOPWORDS
    }


def retrieve(
    question: str,
    documents: list[PolicyDocument] | None = None,
    top_k: int = 3,
) -> list[RetrievedPassage]:
    """Rank policy documents by query-word overlap."""
    if not question.strip():
        raise ValueError("Question must not be empty.")

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    if documents is None:
        documents = load_policy_documents()

    query_tokens = tokenize(question)
    ranked: list[RetrievedPassage] = []

    for document in documents:
        document_tokens = tokenize(document.text)
        score = len(query_tokens & document_tokens)

        if score > 0:
            ranked.append(
                RetrievedPassage(
                    text=document.text,
                    source=document.source,
                    score=score,
                )
            )

    ranked.sort(key=lambda item: (-item.score, item.source))
    return ranked[:top_k]