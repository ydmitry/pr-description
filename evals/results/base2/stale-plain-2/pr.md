TITLE: Add retries to the payments client

## Summary
Adds retries to the payments client.

- `charge` makes up to 3 attempts in total, waiting 0.2s and then 0.4s. It was 5, which is longer than the checkout timeout
- Retries on a 5xx response or a `URLError`; 4xx responses are not retried
- `charge` now requires a `key` argument, sent as the `Idempotency-Key` header and reused on every attempt, so the provider can reject a duplicate charge
- No circuit breaker in the client: the gateway already has one

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test plan
- [x] Unit tests for retry: recovery after two 503s, no retry on a 400

🤖 Generated with [Claude Code](https://claude.com/claude-code)

