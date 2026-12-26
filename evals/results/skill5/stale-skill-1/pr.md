TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts after a 5xx or connection error, and requires an idempotency `key`.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** a response that times out raises `TimeoutError` and is not retried.
**Verified:** `python3 -m unittest discover -s tests`, 2 passed; a silent local server got one attempt.
**Not verified:** that the provider deduplicates by `Idempotency-Key`, which protects retries from charging twice.
**Look at:** callers outside this repo must now pass `key`.

---

## Retry behavior
- 3 attempts, because 5 are longer than the checkout timeout. The waits between them are 0.2 s and 0.4 s.
- 4xx responses are raised at once.
- The same `key` is sent on every attempt of one `charge` call.
- The tests cover recovery after two 503s and no retry on a 400. They do not cover connection errors, running out of attempts, or the header.

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

