# Capstone Risk Register

| ID | Risk | Severity | Mitigation | Owner |
|---|---|---|---|---|
| R1 | Prompt injection | Critical | Input validation, untrusted-document handling, security tests | Developer |
| R2 | Hallucinated answers | High | Grounded prompts, citations, evaluation | Developer |
| R3 | Secret exposure | Critical | Environment variables, secret filtering, safe logging | Developer |
| R4 | API outage | Medium | Timeout, bounded retries, error handling | Developer |
| R5 | Excessive cost | Medium | Token limits, usage tracking, cost monitoring | Developer |
| R6 | Invalid citations | High | Citation validation and regression tests | Developer |
