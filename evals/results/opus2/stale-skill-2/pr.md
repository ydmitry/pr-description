TITLE: Retry charges that fail with a server error

A charge that fails with a server error (5xx) is now tried up to 3 times before the caller sees the failure.

**Why:** charges fail in bursts when the payment provider deploys (INC-88, chart below).
**Risk:** a provider that accepts the request but times out or drops the connection before answering is not retried; the error goes straight to the caller.
**Verified:** the 2 unit tests pass; against a local server returning 503, `charge` sent 3 requests with the same idempotency key.
**Not verified:** that the provider honours the `Idempotency-Key` header, which is what prevents double charges.
**Look at:** the new required `key` argument of `charge`.

---

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## What is retried
`charge` run against a local server, with a 0.5 s timeout:

| Server behaviour | Requests sent | Caller gets |
|---|---|---|
| Returns 503 | 3 | `HTTPError` |
| Closes the connection without answering | 1 | `RemoteDisconnected` |
| Never answers | 1 | `TimeoutError` |

`with_retry` catches `HTTPError` and `URLError`, and `urllib` raises the last two errors as neither. Failures to connect do arrive as `URLError` and are retried by the code; no run covered that. 4xx responses are not retried (unit test).

## What callers must change
`charge(url, body, timeout)` is now `charge(url, body, key, timeout)`. Calls without `key` fail, and a timeout passed as the third positional argument is now taken as the key. Use one unique key per charge.

## Why 3 attempts
Five would take longer than the checkout timeout. The waits between the three are 0.2 s and 0.4 s, and each attempt has its own 5 s timeout by default.

