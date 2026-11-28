import json
from collections import Counter
from pathlib import Path
from statistics import mean

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_PATH = PROJECT_ROOT / "logs" / "requests.jsonl"


def main() -> None:
    if not LOG_PATH.exists():
        print("No trace log found. Run scripts/check_answer.py first.")
        return

    records = []
    with LOG_PATH.open("r", encoding="utf-8") as log_file:
        for line in log_file:
            if line.strip():
                records.append(json.loads(line))

    if not records:
        print("The trace log is empty.")
        return

    statuses = Counter(record.get("status", "unknown") for record in records)
    latencies = [
        record["latency_ms"]
        for record in records
        if isinstance(record.get("latency_ms"), (int, float))
    ]
    source_counts = Counter(
        source.get("source", "unknown")
        for record in records
        for source in record.get("sources", [])
    )

    print("EMPLOYEE SUPPORT AI — TRACE DASHBOARD")
    print("=" * 42)
    print(f"Total requests: {len(records)}")
    print(f"Average latency: {mean(latencies):.2f} ms" if latencies else "Average latency: N/A")
    print(f"Statuses: {dict(statuses)}")
    print(f"Sources cited: {dict(source_counts)}")
    print("\nRecent requests:")
    for record in records[-5:]:
        print(
            f"- {record.get('timestamp', 'unknown')} | "
            f"{record.get('status', 'unknown')} | "
            f"{record.get('latency_ms', 'N/A')} ms | "
            f"{record.get('sources', [])}"
        )


if __name__ == "__main__":
    main()
    