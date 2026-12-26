TITLE: Retry failed charges with an idempotency key

`charge` now retries 5xx responses and connection errors raised as `URLError`, up to 3 attempts, and requires an idempotency `key`.

**Why:** charges were failing; INC-88 ties two spikes to provider deploys.
**Not in scope:** a circuit breaker, since the gateway already has one.
**Risk:** a read timeout or a server disconnect without a response is still not retried.
**Verified:** `python3 -m unittest discover -s tests`, 2 passed.
**Not verified:** that the provider deduplicates on `Idempotency-Key`.
**Look at:** the uncaught errors in `payments/retry.py`.

---

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Which failures are retried
| Failure | Attempts |
|---|---|
| HTTP 5xx | up to 3, waiting 0.2 s then 0.4 s |
| `URLError` (e.g. connection refused) | up to 3, same waits |
| HTTP 4xx | 1 |
| Server accepts, then stalls past the timeout (`TimeoutError`) | 1 |
| Server reads the request, then closes (`RemoteDisconnected`) | 1 |

The last two were run against a local socket server through `charge`. The `retry.py` docstring says a lost connection is retried, which does not hold for these cases.

## For callers
- The signature is now `charge(url, body, key, timeout=5)`. Callers must pass `key`; this repo has no calls to `charge`. All attempts of one call send the same key.
- A call can now take longer: three attempts that each run close to the 5 s timeout before failing, plus the waits, come to about 15.6 s. Attempts were cut from 5 to 3 because of the checkout timeout, whose value is not in this repo.

## Test coverage
The two tests cover recovery after two 503s and no retry on a 400. They do not cover `URLError`, running out of attempts, the delays or the header.

