TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts on a 5xx or `URLError`, and callers must pass an idempotency `key`.

**Why:** charges fail, with spikes during provider deploys (INC-88).
**Risk:** response timeouts and dropped connections are still not retried.
**Verified:** 2 retry unit tests passed; a local probe showed one attempt on timeout or disconnect.
**Not verified:** that the provider deduplicates on `Idempotency-Key`, which is what prevents double charges.
**Look at:** whether 3 attempts fit the checkout timeout (worst case about 15.6 s).

---

## Retry behaviour
- Retried: HTTP 5xx and `URLError`, after waits of 0.2 s and 0.4 s. The last error is raised.
- Not retried: HTTP 4xx, `TimeoutError` while waiting for the response, `ConnectionResetError` when the server closes without replying.
- Worst case: 3 attempts × 5 s timeout + 0.6 s of waiting. The timeout applies to each blocking socket operation, so a slow response can take longer.
- `charge(url, body, key, timeout=5)`: `key` is new and required. No caller in this repo needs updating; any caller elsewhere does.

No circuit breaker here: the gateway already has one.

## Failed charges, 1–7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

