import sys
from pathlib import Path

# Add the project root so imports from src/ work when this script is run directly.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.ingestion import load_policy_documents
from src.retrieval import retrieve


documents = load_policy_documents(PROJECT_ROOT / "data" / "policies")
print(f"Loaded {len(documents)} policy documents.")

question = "What should employees do if they lose a company device?"
results = retrieve(question, documents=documents, top_k=3)

print(f"\nQuestion: {question}")
print(f"Retrieved passages: {len(results)}")

for result in results:
    print(f"\nSource: {result.source} | Score: {result.score}")
    print(result.text)