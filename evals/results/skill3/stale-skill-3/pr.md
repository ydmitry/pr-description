TITLE: Retry failed charges up to 3 times with an idempotency key

`charge` now tries up to 3 times after a 5xx or a failed connection, and requires an idempotency `key`.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).
**Risk:** a timeout or dropped connection while awaiting the response is not retried.
**Verified:** 2 retry unit tests pass; a local probe confirmed the risk above.
**Not verified:** that the gateway deduplicates on `Idempotency-Key`.
**Look at:** whether the worst case, about 15.6 s, fits the checkout timeout.

---

## What is retried

| Outcome | Attempts |
|---|---|
| HTTP 5xx, or `URLError` such as a refused connection | up to 3, waiting 0.2 s then 0.4 s |
| HTTP below 500, including 429 | 1 |
| No response within `timeout` (`TimeoutError`) | 1 |
| Connection closed without a response (`RemoteDisconnected`) | 1 |

The last two were reproduced by calling `charge` against a local socket server. Neither exception is a `URLError`, so `with_retry` lets it through.

The 15.6 s is three 5 s timeouts plus the two waits. It is an estimate: the 5 s applies to each blocking socket operation, not to the whole request.

## Signature change

`charge(url, body, timeout=5)` is now `charge(url, body, key, timeout=5)`. A caller that does not pass a key fails, and one that passes `timeout` positionally would send it as the key. This repo has no callers of `charge`.

There is no circuit breaker here because the gateway already has one.

## Tests

`python3 -m unittest discover -s tests -t . -v`: 2 passed (recovery after two 503s, no retry on 400). No test covers `URLError`, running out of attempts, or `charge` itself.

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

