TITLE: Add retries to the payments client

## Summary
Adds retries to the payments client.

- `charge` makes up to 3 attempts, waiting 0.2s and then 0.4s between them. It retries after a 5xx or a `URLError`, not after a 4xx
- `charge` now requires a `key` argument, sent as the `Idempotency-Key` header. Every attempt reuses it, so the provider can recognize a retry and not charge twice
- No circuit breaker here: the gateway already has one

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test plan
- [x] Unit tests for retry

