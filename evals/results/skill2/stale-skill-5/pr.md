TITLE: Retry charges after a 5xx or a failed connection

`charge` now makes up to 3 attempts after a 5xx or a failure to connect, sending the same idempotency key each time.

**Why:** charges fail, with two spikes on 1–7 December during the provider's deploys (INC-88).
**Not in scope:** a circuit breaker; the gateway already has one.
**Risk:** a response timeout or a dropped connection is still not retried. `charge` now requires `key` before `timeout`, so an old `charge(url, body, 10)` sends 10 as the key.
**Verified:** `python3 -m unittest`, 2 passed; a local probe showed one attempt only for a silent server and for a closed connection.
**Not verified:** that the provider deduplicates on `Idempotency-Key`; no test covers `charge` or connection failures.
**Look at:** total wait against the checkout timeout.

---

## Retry behaviour

| Failure | Attempts |
|---|---|
| HTTP 5xx | 3 |
| `URLError`, such as a failure to connect | 3 |
| HTTP 4xx | 1 |
| Timeout waiting for the response (`TimeoutError`) | 1 |
| Server closes without responding (`RemoteDisconnected`) | 1 |

The waits between attempts are 0.2 s and 0.4 s. The 5 s timeout applies to each blocking network operation, so three slow attempts can take about 15.6 s or more.

## Failed charges, 1–7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

