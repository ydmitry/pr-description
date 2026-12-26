TITLE: Retry failed charges up to 3 times with an idempotency key

`charge` now makes up to 3 attempts on a 5xx or connection failure, and callers must pass an idempotency `key`.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** a read timeout or a connection dropped before the response is still not retried.
**Verified:** 2 unit tests passed; a local server saw one attempt for each of those two failures.
**Not verified:** that the provider deduplicates on `Idempotency-Key`.
**Look at:** the exceptions caught in `payments/retry.py`.

---

## Failed charges, 1–7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## What is retried

| Failure | Attempts |
|---|---|
| HTTP 5xx | up to 3 |
| `URLError`, such as a refused connection | up to 3 |
| HTTP 4xx | 1 |
| Server accepts the request, then stays silent (`TimeoutError`) | 1 |
| Server closes without responding (`RemoteDisconnected`) | 1 |

The waits between attempts are 0.2 s and 0.4 s. The limit is 3 because 5 attempts would be longer than the checkout timeout. If every attempt takes the full 5 s timeout and is retried, the total is about 15.6 s.

The last two rows were run against a local server with a 1 s timeout. The unit tests cover recovery after two 503s and no retry on a 400.

## Caller change
`charge(url, body, timeout=5)` is now `charge(url, body, key, timeout=5)`. This repository has no other callers of it.

