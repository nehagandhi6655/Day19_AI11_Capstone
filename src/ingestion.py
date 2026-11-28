from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class PolicyDocument:
    text: str
    source: str


def load_policy_documents(
    policies_dir: str | Path = "data/policies",
) -> list[PolicyDocument]:
    """Load Markdown policy files, preserving each filename as its source."""
    directory = Path(policies_dir)

    if not directory.exists():
        raise FileNotFoundError(f"Policy directory not found: {directory}")

    documents: list[PolicyDocument] = []

    for path in sorted(directory.glob("*.md")):
        text = path.read_text(encoding="utf-8").strip()

        if text:
            documents.append(
                PolicyDocument(
                    text=text,
                    source=path.name,
                )
            )

    if not documents:
        raise ValueError(f"No non-empty Markdown files found in {directory}")

    return documents