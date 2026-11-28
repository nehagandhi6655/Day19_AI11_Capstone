import unittest
from pathlib import Path

from src.ingestion import load_policy_documents
from src.retrieval import retrieve


PROJECT_ROOT = Path(__file__).resolve().parents[1]
POLICIES_DIR = PROJECT_ROOT / "data" / "policies"


class RetrievalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = load_policy_documents(POLICIES_DIR)

    def test_lost_device_policy_ranks_first(self):
        results = retrieve(
            "What should employees do if they lose a company device?",
            documents=self.documents,
            top_k=3,
        )

        self.assertTrue(results)
        self.assertEqual(results[0].source, "document_15.md")
        self.assertIn("reported immediately", results[0].text.lower())

    def test_empty_question_is_rejected(self):
        with self.assertRaises(ValueError):
            retrieve("   ", documents=self.documents)

    def test_top_k_must_be_positive(self):
        with self.assertRaises(ValueError):
            retrieve("lost company device", documents=self.documents, top_k=0)


if __name__ == "__main__":
    unittest.main()
    