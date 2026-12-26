TITLE: Retry charges on 5xx and URLError, with an idempotency key

`charge` now makes up to 3 attempts on an HTTP 5xx or `URLError`, and requires an idempotency `key`, sent as `Idempotency-Key`.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).  
**Not in scope:** a circuit breaker; the gateway already has one.  
**Risk:** callers must pass `key`. A response timeout or dropped connection still fails on the first attempt.  
**Verified:** 2 retry tests pass; a local server reproduced both single-attempt failures.  
**Not verified:** `URLError` retries, backoff delays, the header, the provider's handling of it.  
**Look at:** `payments/retry.py`: which failures should retry.

---

## Failures that are not retried
`with_retry` catches `HTTPError` and `URLError`. Run against a local server with `timeout=0.3`:

| Server behaviour | Raised by `charge` | Attempts |
|---|---|---|
| Closes the connection without replying | `RemoteDisconnected` | 1 |
| Accepts and never replies | `TimeoutError` | 1 |

## Time spent retrying
The waits are 0.2 s and 0.4 s. With the 5 s socket timeout, three slow 5xx replies can take about 15.6 s or more. Attempts were cut from 5 to 3 because 5 ran longer than the checkout timeout; that timeout is not in this repo, so 3 was not checked against it.

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

