TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts after a 5xx or a failed connection, and requires an idempotency key.

**Why:** charges failed last week (chart below), with no retry.
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** slow or dropped responses raise `TimeoutError` or `RemoteDisconnected` and are not retried.
**Verified:** 2 unit tests pass; a local server showed one attempt for both failures under Risk.
**Not verified:** the provider honouring `Idempotency-Key`; `charge` against a successful or 5xx response.
**Look at:** whether 3 attempts fit the checkout timeout.

---

## Behaviour of `charge`

- The signature is now `charge(url, body, key, timeout=5)`. A caller that passed `timeout` as the third argument would now send it as the key. This repo has no callers.
- The key is sent as `Idempotency-Key` and is the same on every attempt.
- Retried: HTTP 5xx and `URLError`, after waits of 0.2 s and 0.4 s. HTTP 4xx is raised at once.

## Time against the checkout timeout

Attempts went from 5 to 3 because 5 ran longer than the checkout timeout. The 5 s `timeout` applies to each attempt, not to the whole call, so three slow failures plus the waits can still take about 15.6 s or more.

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

