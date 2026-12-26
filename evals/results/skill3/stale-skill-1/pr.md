TITLE: Retry failed charges up to 3 times with an idempotency key

`charge` now makes up to 3 attempts on a 5xx or connection failure, and requires a new `key` argument, sent as `Idempotency-Key`.

**Why:** charges have been failing; Priya ties two spikes to provider deploys (INC-88).
**Risk:** a silent provider or a dropped connection after sending is still not retried.
**Verified:** `python3 -m unittest discover -s tests`, 2 passed; a local server returning 503 got 3 attempts.
**Not verified:** that the provider deduplicates on `Idempotency-Key`; without that, retries could charge twice.
**Look at:** whether 3 attempts fit the checkout timeout.

---

## Retry behaviour
- Retries on HTTP 5xx and `URLError`, waiting 0.2 s, then 0.4 s. 4xx errors are raised at once.
- All attempts in one `charge` call send the same key.
- Existing calls to `charge(url, body)` must now pass `key`.
- There is no circuit breaker here: the gateway already has one.

## Failures that are not retried
Run against a local server with `timeout=0.3`:

| Server behaviour | Attempts | Raised |
|---|---|---|
| returns 503 | 3 | `HTTPError` |
| closes the connection after reading the request | 1 | `RemoteDisconnected` |
| never answers | 1 | `TimeoutError` |

## Time budget
With the default 5 s timeout, three slow 5xx responses can take about 15.6 s including the waits. The checkout timeout is not in this repo.

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

