TITLE: Retry failed charges, with an idempotency key

`charge` now retries 5xx responses and connection errors raised as `URLError`, up to 3 attempts, and requires an idempotency `key`.

**Why:** charges fail in spikes during the provider's deploys (INC-88).
**Risk:** a response timeout or a dropped connection after sending is still not retried.
**Verified:** 2 unit tests pass; a local server showed that timeout and drop each get one attempt.
**Not verified:** that the provider deduplicates on `Idempotency-Key`; without that, a retry could charge twice.
**Look at:** whether callers can wait through 3 attempts before checkout times out.

---

## Retry behaviour

- Retried: HTTP 5xx and `URLError`, waiting 0.2 s and then 0.4 s. 4xx errors are raised at once.
- 3 attempts, because 5 outlast the checkout timeout. With the default 5 s timeout, three slow attempts that each end in a retried error can still take about 15.6 s.
- Not retried: `TimeoutError` while waiting for the response, and `ConnectionResetError` or similar when the connection drops at that point. They reach the caller after one attempt, although the docstring in `retry.py` says a lost connection is retried.
- Callers must pass `key`: `charge(url, body, key, timeout=5)`. `timeout` moved from third to fourth position. I found no callers in this repo.
- There is no circuit breaker here; the gateway already has one.

## Test output

`python3 -m unittest discover -s tests -v`: `test_recovers` and `test_client_errors_are_not_retried` pass. No CI checks are reported on this branch. The tests do not cover `URLError`, running out of attempts, or the header.

## Failed charges, 1–7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

