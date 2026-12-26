TITLE: Retry failed charges with an idempotency key

`charge` now retries a 5xx response or a failed connection, up to 3 attempts in all, and sends the caller's idempotency key with each one.

**Why:** charges fail, including in spikes during the provider's deploys (INC-88, chart below).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** a read timeout or a connection dropped before the reply is still not retried. `charge` also now requires `key`, so existing callers must pass it.
**Verified:** `python3 -m unittest discover -s tests -t .` on dd6c2ff, 2 passed. A local server that never replied, and one that closed the connection, each got 1 attempt.
**Not verified:** no test covers retrying a failed connection, giving up after 3 attempts, the backoff delays or the header. That the provider deduplicates on `Idempotency-Key` was not checked.
**Look at:** whether the worst case fits the checkout timeout.

---

## Worst-case wait

With the default 5 s timeout, three slow 5xx replies take about 15.6 s: three requests of up to 5 s, plus waits of 0.2 s and 0.4 s. The 5 s limit applies to each blocking socket operation, so it is not a strict cap on a whole request.

## Failed charges, 1-7 December

![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

