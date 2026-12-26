TITLE: Retry failed charges in the payments client

## Summary
Adds retries to the payments client.

- `charge` makes up to 3 attempts in total, waiting 0.2s and then 0.4s between them. 5 attempts would have run longer than the checkout timeout.
- It retries on 5xx responses and `URLError`; 4xx responses are not retried
- `charge` now requires an idempotency key from the caller, sent as `Idempotency-Key` on every attempt so that a retry doesn't charge twice
- No circuit breaker in the client, since the gateway already has one

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test plan
- [x] Unit tests: recovery after two 503s, no retry on a 400

🤖 Generated with [Claude Code](https://claude.com/claude-code)

