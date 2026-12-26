TITLE: Retry charges after a 5xx or URLError

`charge` now tries up to 3 times after a 5xx or a `URLError`, and requires an idempotency `key`.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** response timeouts and dropped connections are still not retried, despite the retry code's "lost connection" wording.
**Verified:** 2 unit tests pass; a local server that stalled or closed the connection got only one attempt.
**Not verified:** that the provider deduplicates by `Idempotency-Key`; a successful charge over HTTP.
**Look at:** whether those unretried failures should be retried, in `payments/retry.py`.

---

## Retry behaviour

- **Retried:** HTTP 5xx and `URLError`, waiting 0.2 s and then 0.4 s. Other HTTP errors are raised at once.
- **Attempts:** 3, because 5 outlast the checkout timeout. With the default 5 s timeout, three slow failures can still take over 15 s.
- **Not retried:** `TimeoutError` while waiting for the response, and `RemoteDisconnected` when the server closes without replying.
- **Signature:** `charge(url, body, key, timeout=5)`. Callers must pass `key`, which is sent unchanged on every attempt. No caller of `charge` exists in this repo.

The unit tests cover recovery after two 503s and no retry on a 400. Neither covers `URLError`, running out of attempts, or the header.

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

