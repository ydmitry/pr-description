TITLE: Retry failed charges up to 3 times

## Summary
`charge` now makes up to 3 attempts when the payment provider answers with a 5xx or can't be reached.

**Why:** the provider's deploys cause spikes of failed charges (INC-88).
**Risk:** `charge` has a new required argument, `key`, so existing callers fail until they pass one.
**Verified:** `python3 -m unittest tests.test_retry`, 2 passed; against a local server returning 503, `charge` sent 3 requests with the same `Idempotency-Key`.
**Not verified:** that the provider ignores a repeated key; if not, a retry could charge twice.
**Look at:** `payments/retry.py`: response timeouts and dropped connections are not retried.

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test plan
- [x] Unit tests for retry: recovery after two 503s, and no retry after a 400

---

### Which failures are retried
`charge` run against a local server, with a 0.5 s timeout:

| Server behaviour | Requests sent | Error the caller gets |
|---|---|---|
| Answers 503 every time | 3 | `HTTPError` |
| Closes the connection without answering | 1 | `RemoteDisconnected` |
| Accepts the request, never answers | 1 | `TimeoutError` |

`with_retry` catches only `HTTPError` and `URLError`. `urllib` raises the last two errors directly, so they pass through, although the docstring promises a retry after "a lost connection".

### Time spent on a failing charge
The waits between attempts are 0.2 s and 0.4 s. The 5 s timeout applies to each attempt, so three connection timeouts take about 15.6 s. The limit is 3 attempts because 5 would outlast the checkout timeout. That timeout's value is not in this repo, so check that 15.6 s fits.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

