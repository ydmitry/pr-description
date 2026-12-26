TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts when the provider returns a 5xx or `urlopen` raises `URLError`, instead of failing on the first error.

**Why:** charges were failing; the chart below shows 1-7 December, with two spikes during provider deploys (INC-88).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** read timeouts and dropped connections are still not retried. `charge` now requires a `key` argument, so existing callers must pass one.
**Verified:** `python3 -m unittest discover -s tests` on af11ca3, 2 passed; a stubbed call confirmed which errors are retried.
**Not verified:** `charge` itself and the idempotency header have no test.
**Look at:** whether 3 attempts fit within the checkout timeout.

---

## Which errors are retried

Calls made through `with_retry` with a stub that always raises:

| Error | Attempts |
|---|---|
| `URLError` | 3 |
| `TimeoutError` | 1 |
| `http.client.RemoteDisconnected` | 1 |
| `ConnectionResetError` | 1 |

HTTP errors below 500 are raised at once.

## Worst-case duration

The waits are 0.2 s and 0.4 s. The 5 s `timeout` applies to each blocking socket operation, not to the whole call, so three slow attempts can take 15.6 s or longer.

## Idempotency key

The caller's `key` is sent as `Idempotency-Key`, the same on every attempt. Preventing a double charge depends on the provider honoring it.

## Failed charges, 1-7 December

![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

