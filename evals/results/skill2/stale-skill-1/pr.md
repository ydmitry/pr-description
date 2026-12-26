TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts on an HTTP 5xx or a connection error, and requires an idempotency `key`.

**Why:** charges failed in spikes during the provider's deploys (INC-88).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** read timeouts and dropped responses are still not retried. Callers must now pass `key`.
**Verified:** `python3 -m unittest`, 2 passed. A local server answering 503 got 3 requests; a slow or dropped response got 1.
**Not verified:** connection-error retries, and whether the provider honors `Idempotency-Key`.
**Look at:** whether retry time fits the checkout timeout: each attempt can wait 5 s, plus 0.6 s of backoff.

---

## Failed charges by hour, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

