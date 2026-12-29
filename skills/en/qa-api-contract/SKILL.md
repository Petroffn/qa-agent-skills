---
name: qa-api-contract
description: "Compare an API's observed responses with the supplied contract in a test environment."
---

# qa-api-contract

1. Identify the contract version, base URL, authentication and operations in scope.
2. Use representative valid and invalid inputs. Check status, headers and body constraints such as required fields, nullability and enum values. Exercise pagination or idempotency when documented and relevant.
3. Run writes only with authorized test data and a known cleanup strategy. Redact secrets and personal data from evidence.
4. Return differences with the operation, contract clause and redacted request and response evidence. Keep unknown or untested behavior explicit.
