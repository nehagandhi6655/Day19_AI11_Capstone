# Employee Support AI Assistant

A read-only assistant for answering employee HR and IT policy questions using approved Markdown policy documents.

## What it does

- Loads policy documents from `data/policies/`.
- Validates user questions with input guardrails.
- Ranks policy documents using normalized query-word overlap.
- Returns the best matching policy text with its source filename and retrieval score.
- Returns a safe “no evidence” response when no policy passage matches.
- Records request status, latency, and sources in a trace.

## Current implementation

The current retrieval implementation uses token overlap, a small set of word-form normalizations, and stopword filtering. It does not currently call a generative language model or use embeddings or a vector database.

The project specification lists target success thresholds. Those are goals, not measured results.

## Requirements

- Python 3.13
- No third-party Python packages are required by the current implementation.

## Setup

Run these commands from the project root in PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If the virtual environment is already active, you can skip the setup commands.

## Run the sample question

```powershell
python scripts\check_answer.py
```

The script asks a sample question about a lost company device and prints the structured response, including its answer and source.

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

## Evaluate retrieval

```powershell
python scripts\evaluate_retrieval.py
```

The evaluation uses the cases in `evals/retrieval_cases.json` and checks top-1 source accuracy against a minimum threshold of `0.80` (80%) by default.

To override the threshold for a local run:

```powershell
$env:RETRIEVAL_MIN_ACCURACY = "0.90"
python scripts\evaluate_retrieval.py
Remove-Item Env:RETRIEVAL_MIN_ACCURACY
```

## Continuous integration

GitHub Actions runs the unit tests and retrieval evaluation on pushes and pull requests. The workflow uses Python 3.13 and sets the retrieval minimum top-1 accuracy threshold to 80%.

## Project structure

```text
data/policies/       Approved Markdown policy documents
docs/                Project specification, risk register, checkpoint notes
evals/               Retrieval evaluation cases
scripts/             Sample answer, retrieval checks, evaluation, trace dashboard
src/                 Ingestion, retrieval, guardrails, answer pipeline, tracing
tests/               Unit tests
.github/workflows/   GitHub Actions CI workflow
```

## Scope and limitations

The assistant is intended for read-only policy Q&A. It does not access employee databases, change employee records, send emails, create support tickets, or make employment or legal decisions.

The project requires human review before pilot deployment. See `docs/problem_spec.md` and `docs/risk_register.md` for the specification and recorded risks.
