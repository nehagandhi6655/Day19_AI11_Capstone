import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.answer import answer_question


question = "What should employees do if they lose a company device?"
result = answer_question(question)

print(f"Question: {question}")
print(json.dumps(result, indent=2))