TITLE: Retry failed charges up to 3 times

A charge that fails with a server error or cannot connect is now tried up to 3 times before the caller sees the error.

**Why:** charges fail in spikes when the payment provider deploys (INC-88).
**Not in scope:** a circuit breaker, because the gateway already has one.
**Risk:** a charge that times out or loses its connection while waiting for the reply is still not retried.
**Verified:** `python3 -m unittest`, 2 passed; against a local server returning 503, `charge` sent 3 requests with the same idempotency key.
**Not verified:** that the provider honours the `Idempotency-Key` header.
**Look at:** which errors `payments/retry.py` retries.

---

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## What is retried

`charge` run against a local server, with a 1-second timeout:

| Server does | Requests sent | Caller gets |
|---|---|---|
| returns 503 every time | 3 | `HTTPError` 503 after 0.6 s |
| accepts the request, never replies | 1 | `TimeoutError` |
| closes the connection without replying | 1 | `ConnectionResetError` |

The last two are not retried because `with_retry` catches only `HTTPError` and `URLError`. 4xx errors are not retried either, by design.

## What callers need to change

`charge(url, body, timeout=5)` is now `charge(url, body, key, timeout=5)`. `key` is required and is sent as the `Idempotency-Key` header, the same on every attempt, so the provider can recognise a repeat. A caller that passes the timeout as the third positional argument now passes it as the key.

## How long a charge can take

The waits between attempts are 0.2 s and 0.4 s. The timeout applies to each attempt, so three attempts that each take close to 5 s last about 15.6 s. Review lowered the limit from 5 attempts because 5 outlast the checkout timeout.

