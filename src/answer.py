from pathlib import Path

from src.guardrails import validate_question
from src.ingestion import load_policy_documents
from src.retrieval import retrieve
from src.tracing import elapsed_ms, start_timer, write_trace


PROJECT_ROOT = Path(__file__).resolve().parents[1]
POLICIES_DIR = PROJECT_ROOT / "data" / "policies"


def answer_question(question: str) -> dict:
    """Return a policy-grounded answer with its source and a request trace."""
    validate_question(question)
    start_time = start_timer()

    documents = load_policy_documents(POLICIES_DIR)
    results = retrieve(question, documents=documents, top_k=1)

    if not results:
        write_trace(
            question=question,
            status="no_evidence",
            latency_ms=elapsed_ms(start_time),
            sources=[],
        )

        return {
            "status": "no_evidence",
            "answer": (
                "I could not find a relevant policy passage "
                "to answer this question."
            ),
            "sources": [],
        }

    best = results[0]

    # Return the policy text verbatim to avoid adding unsupported details.
    policy_text = best.text.strip()

    if "\n" in policy_text:
        _, policy_text = policy_text.split("\n", 1)
        policy_text = policy_text.strip()

    sources = [
        {
            "source": best.source,
            "score": best.score,
        }
    ]

    write_trace(
        question=question,
        status="answered",
        latency_ms=elapsed_ms(start_time),
        sources=sources,
    )

    return {
        "status": "answered",
        "answer": policy_text,
        "sources": sources,
    }