TITLE: Add retries to the payments client

## Summary
Adds retries to the payments client.

- `charge` makes up to 3 attempts with exponential backoff (0.2 s, then 0.4 s). 5 attempts would be longer than the checkout timeout
- Retries on 5xx responses and `URLError` (such as a failed connection). 4xx responses are not retried, and neither is a timeout while waiting for the response
- `charge` now requires a `key` argument, sent as the `Idempotency-Key` header on every attempt, so a retry can't charge twice
- No circuit breaker in the client: the gateway already has one

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test plan
- [x] Unit tests for retry: recovery after two 503s, no retry on a 400

