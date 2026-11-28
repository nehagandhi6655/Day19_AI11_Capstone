import json
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_PATH = PROJECT_ROOT / "logs" / "requests.jsonl"


def write_trace(
    *,
    question: str,
    status: str,
    latency_ms: float,
    sources: list[dict[str, Any]],
) -> None:
    """Append one trace record to a local JSONL file."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "latency_ms": round(latency_ms, 2),
        "sources": sources,
        "question_length": len(question),
    }

    with LOG_PATH.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")


def start_timer() -> float:
    return perf_counter()


def elapsed_ms(start_time: float) -> float:
    return (perf_counter() - start_time) * 1000