TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts after a 5xx or a failed connection, and requires an idempotency `key`.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).
**Risk:** a response timeout or dropped connection after sending is still not retried, and existing `charge(url, body)` calls now fail.
**Verified:** 2 unit tests passed; local runs of silent and dropping servers got one attempt each.
**Not verified:** that the provider honors `Idempotency-Key`, which protects against double charges.
**Look at:** whether 3 attempts, about 15.6 s with 5 s timeouts, fit the checkout timeout.

---

## Retry behaviour
- Retried: HTTP 5xx and `URLError` (such as a refused connection), after waits of 0.2 s and then 0.4 s.
- Not retried: HTTP 4xx, and `TimeoutError` or `RemoteDisconnected` raised while waiting for the response. The docstring in `payments/retry.py` says a lost connection is retried, which does not hold for these.
- Callers must pass the same `key` if they call `charge` again for the same payment.
- The 15.6 s is three 5 s timeouts plus the waits. The timeout applies to each blocking socket operation, so it is not a hard cap.

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

