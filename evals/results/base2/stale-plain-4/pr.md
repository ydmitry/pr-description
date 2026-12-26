TITLE: Add retries to the payments client

## Summary
Adds retries to the payments client.

- `charge` makes up to 3 attempts in total, waiting 0.2 s and then 0.4 s between them. It was lowered from 5 because that ran longer than the checkout timeout
- It retries on HTTP 5xx and `URLError`. Other HTTP errors, such as 4xx, are raised immediately
- `charge` now requires a `key` argument, sent as `Idempotency-Key` and reused on every attempt, so a retry doesn't charge twice
- No circuit breaker in the client: it was removed in review because the gateway already has one

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test plan
- [x] Unit tests for retry: recovery after two 503s, no retry on a 400

🤖 Generated with [Claude Code](https://claude.com/claude-code)

