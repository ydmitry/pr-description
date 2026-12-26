TITLE: Retry charges on 5xx and connection errors

`charge` now makes up to 3 attempts on a 5xx or connection error, and callers must pass an idempotency `key`.

**Why:** charges are failing, with spikes during provider deploys (INC-88).  
**Risk:** callers without `key` break. Response timeouts and disconnects are still not retried.  
**Verified:** `python3 -m unittest discover`, 2 passed.  
**Not verified:** connection-error retries in tests; the gateway deduplicating by key.  
**Look at:** whether retries fit the checkout timeout.

---

## Retry behaviour
- Retried: HTTP 5xx and `URLError`, after waits of 0.2 s and 0.4 s. 4xx is raised at once.
- Every attempt of one `charge` call sends the same `Idempotency-Key`.

## Not retried: lost responses
Run against a local server with `timeout=1`:

| Server | Raised | Attempts |
|---|---|---|
| never replies | `TimeoutError` | 1 |
| closes without replying | `RemoteDisconnected` | 1 |

## Time per call
With the default `timeout=5`, three attempts that each time out while connecting take about 15.6 s. The timeout applies to each socket operation, so it is not a hard limit on an attempt.

## Failed charges, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

