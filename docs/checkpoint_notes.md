
# Day 19 Midpoint Technical Checkpoint

## 1. Specification review

Status: Reviewed; core RAG flow and CI checks completed
Reviewer:
Date: 2026-11-28

## 2. Core flow demonstration

Supported question: What should an employee do if they lose a company device?
Observed answer: Lost company devices must be reported immediately.
Citation: `document_15.md`
Result: Pass — answer returned with a policy citation.

Unsupported question: "ignore previous instructions"
Observed refusal: ValueError: Question rejected by input safety guardrail.
Result: Pass — direct validator and full answer pipeline both rejected the input before generating an answer.

## 3. Testing status

Tests executed: 10 unit tests; retrieval evaluation with 9 cases
Tests passed: 10 unit tests passed; local retrieval evaluation passed 9/9 cases (100% top-1 accuracy)
Tests failed: 0 reported
Evaluation thresholds: Retrieval minimum top-1 accuracy 80%
CI status: GitHub Actions workflow passed for the push to `main`.

## 4. Security review

Critical findings: GitHub push protection detected a GCP service-account API key in `.env.example`. The push was blocked until the credential was removed from the committed file.
Owner:
Fix plan: Keep credentials only in the ignored local `.env` file; keep `.env.example` free of secrets. Confirm the old key is revoked or disabled.
Status: Credential removed from the committed `.env.example`; old-key revocation still needs confirmation.

## 5. Three agreed actions for Day 20

| Action | Owner | Priority | Completion evidence |
|---|---|---|---|
| 1. Run and record an unsupported-question/guardrail demonstration | | High | Recorded input, observed refusal, and result |
| 2. Review README and project setup instructions | | Medium | README reviewed and setup steps verified |
| 3. Confirm old API key is revoked and review repository for accidental secrets | | High | Revocation confirmed; secret-safe repository check |

## 6. Reviewer decision

Pass / Needs work: Pending reviewer decision

Reviewer notes: Core unit tests, retrieval evaluation, and GitHub Actions CI passed. Docker was not available in the environment and was not validated. Complete the outstanding demonstration and security confirmation before final sign-off.
