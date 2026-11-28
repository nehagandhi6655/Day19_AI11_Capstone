# Employee Support AI Assistant

## Problem statement
Employees need a reliable way to find answers to common HR and IT support questions.

The assistant retrieves relevant information from approved policy documents and generates answers grounded in that evidence.

## Intended users
Employees seeking HR and IT policy information.

## Scope
- Answer questions about approved HR and IT policies.
- Retrieve relevant document chunks.
- Provide citations for factual claims.
- Refuse unsupported questions.
- Return structured responses.
- Record evaluation and operational metrics.

## Out of scope
- Accessing employee databases.
- Changing employee records.
- Sending emails or creating support tickets.
- Making employment or legal decisions.
- Accessing confidential information outside approved documents.

## Core workflow
1. Receive and validate a user question.
2. Retrieve relevant document chunks.
3. Apply a retrieval relevance threshold.
4. Generate an evidence-grounded answer.
5. Validate the response structure and citations.
6. Return an answer or safe refusal.
7. Record latency, token usage, and errors.

## Success metrics
- Recall@5 >= 0.80
- MRR@5 >= 0.70
- Grounded answer rate >= 0.90
- Answer relevance >= 0.80
- Citation validity = 1.00
- Structured output validation = 1.00
- Critical security failures = 0

These are target thresholds, not measured results.

## Human verification
A reviewer will inspect evaluation results, security findings, sample answers, and failure cases.

## Risks
- Prompt injection in user questions or documents.
- Unsupported or hallucinated answers.
- Incorrect or fabricated citations.
- Exposure of secrets or sensitive information.
- API outages, timeouts, and rate limits.
- Excessive model cost or latency.
- Malicious or malformed inputs.

## Security controls
- Treat retrieved documents as untrusted evidence.
- Do not execute instructions contained in documents.
- Restrict the assistant to read-only policy Q&A.
- Never expose secrets in answers or logs.
- Validate inputs and structured outputs.
- Use a relevance threshold and safe refusal.
- Run prompt-injection and regression tests.

## Reliability controls
- API timeouts and bounded retries.
- Clear error responses.
- Health checks.
- Failure and latency logging.
- Evaluation thresholds enforced in CI.

## Human approval
The project must be reviewed before pilot deployment.
