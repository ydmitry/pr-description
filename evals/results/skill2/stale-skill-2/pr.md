TITLE: Retry failed charges with an idempotency key

`charge` now tries up to 3 times after a 5xx response or a `URLError`, waiting 0.2 s and then 0.4 s, and sends an idempotency key with each attempt.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).
**Risk:** `charge` now requires a `key` argument. A response timeout or a dropped connection while awaiting the reply is still not retried.
**Verified:** `python3 -m unittest discover -s tests` on dd6c2ff, 2 passed.
**Not verified:** no test covers `charge`, the idempotency header, `URLError` retries or running out of attempts. That the provider deduplicates on `Idempotency-Key` was not checked.
**Look at:** whether the worst case, about 15.6 s (three 5 s timeouts plus waits), fits the checkout timeout.

---

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Which errors are retried
A local run of `with_retry` with each error raised on every call:

| Error | Calls made |
|---|---|
| `URLError` | 3 |
| `TimeoutError` | 1 |
| `http.client.RemoteDisconnected` | 1 |

4xx responses are not retried. There is no circuit breaker in this client because the gateway already has one.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

