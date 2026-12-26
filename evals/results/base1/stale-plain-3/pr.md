TITLE: Add retries and a circuit breaker to the payments client

## Summary
Adds retries to the payments client.

- `charge` makes up to 3 attempts, waiting 0.2s and then 0.4s between them. 5 attempts would outlast the checkout timeout
- It retries on a 5xx response or a `URLError`. 4xx responses are not retried, and neither is a timeout or disconnect while waiting for the response
- `charge` now requires a `key` argument, sent as the `Idempotency-Key` header and reused on every attempt so the provider can recognize a retry
- No circuit breaker in the client: the gateway already has one

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test plan
- [x] Unit tests for retry: recovers after two 503s, does not retry a 400

