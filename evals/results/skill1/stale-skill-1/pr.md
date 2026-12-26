TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts on a 5xx or a failed connection, with the same `Idempotency-Key`. Callers must pass that `key`.

**Why:** failed charges; spikes came from provider deploys (INC-88).  
**Not in scope:** a circuit breaker; the gateway has one.  
**Risk:** timeouts or drops while awaiting the response are not retried. Attempts and waits can total about 15.6 s.  
**Verified:** 2 retry tests pass; a local probe showed one attempt for timeout and drop.  
**Not verified:** key sending, provider deduplication, checkout's time limit.  
**Look at:** `payments/retry.py`.

---

## Retry behaviour

| Failure | Attempts |
|---|---|
| HTTP 5xx | up to 3, waiting 0.2 s then 0.4 s |
| `URLError`, such as a refused connection | up to 3, same waits |
| HTTP 4xx | 1 |
| Timeout or connection reset while awaiting the response | 1 |

The signature is now `charge(url, body, key, timeout=5)`. A caller that passed `timeout` as the third positional argument must be updated. No caller of `charge` is in this repo.

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

