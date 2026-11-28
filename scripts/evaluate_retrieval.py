import json
import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.ingestion import load_policy_documents
from src.retrieval import retrieve


CASES_FILE = PROJECT_ROOT / "evals" / "retrieval_cases.json"
POLICIES_DIR = PROJECT_ROOT / "data" / "policies"
MIN_ACCURACY = float(os.getenv("RETRIEVAL_MIN_ACCURACY", "0.80"))


def main() -> int:
    if not 0.0 <= MIN_ACCURACY <= 1.0:
        print("ERROR: RETRIEVAL_MIN_ACCURACY must be between 0.0 and 1.0.")
        return 2

    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    documents = load_policy_documents(POLICIES_DIR)

    correct = 0

    print(f"Evaluation cases: {len(cases)}")
    print(f"Minimum top-1 accuracy: {MIN_ACCURACY:.1%}")
    print("-" * 72)

    for index, case in enumerate(cases, start=1):
        question = case["question"]
        expected_source = case["expected_source"]

        results = retrieve(question, documents=documents, top_k=3)
        actual_source = results[0].source if results else "NO_RESULT"
        passed = actual_source == expected_source
        correct += int(passed)

        status = "PASS" if passed else "FAIL"
        print(f"{index}. {status}")
        print(f"   Question: {question}")
        print(f"   Expected: {expected_source}")
        print(f"   Actual:   {actual_source}")

    accuracy = correct / len(cases) if cases else 0.0

    print("-" * 72)
    print(f"Top-1 accuracy: {correct}/{len(cases)} = {accuracy:.1%}")

    if accuracy < MIN_ACCURACY:
        print(f"RESULT: FAIL — accuracy is below the {MIN_ACCURACY:.1%} threshold.")
        return 1

    print(f"RESULT: PASS — accuracy meets the {MIN_ACCURACY:.1%} threshold.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())