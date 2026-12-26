TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts on a 5xx or `URLError`, waiting 0.2 s then 0.4 s.

**Why:** charges fail, with spikes during provider deploys (INC-88).  
**Not in scope:** a circuit breaker; the gateway already has one.  
**Risk:** callers must now pass `key`, sent as `Idempotency-Key`. Read timeouts and dropped responses are **not** retried.  
**Verified:** 2 retry tests pass; a local probe saw one attempt for a read timeout and for a dropped connection.  
**Not verified:** provider deduplication by key; total time against the checkout timeout.  
**Look at:** the exceptions caught in `payments/retry.py`.

---

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

