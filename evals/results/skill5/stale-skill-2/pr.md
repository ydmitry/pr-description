TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts on a 5xx or connection error, and requires an idempotency `key`.

**Why:** charges failed in spikes during the provider's deploys (INC-88).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** read timeouts and connections closed without a response are still not retried.
**Verified:** 2 retry tests passed; local calls to silent and closing servers each made only one attempt.
**Not verified:** the provider honoring `Idempotency-Key`; retries on connection errors.
**Look at:** whether 3 attempts, each with a 5-second timeout, fit the checkout timeout.

---

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Retry behavior
- Retried: HTTP 5xx and `URLError`, after waits of 0.2 s and 0.4 s. HTTP 4xx is raised at once.
- Not retried: in the local runs, a silent server raised `TimeoutError` and a closing one `ConnectionResetError`, both after 1 attempt.
- There are 3 attempts because 5 run longer than the checkout timeout. Three slow 5xx responses could still take about 15.6 s or more.
- All attempts within one `charge` call send the same key.
- `charge(url, body, key, timeout=5)`: callers must now pass `key`. There are no callers in this repo.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

