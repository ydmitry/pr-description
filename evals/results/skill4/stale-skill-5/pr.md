TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts on a 5xx or `URLError`, and requires an idempotency `key`.

**Why:** charges fail, with spikes during the provider's deploys (INC-88).
**Not in scope:** circuit breaking; the gateway already does it.
**Risk:** read timeouts and dropped connections while awaiting the response are still not retried.
**Verified:** `python3 -m unittest discover -s tests -t .`, 2 passed.
**Not verified:** that the provider deduplicates on `Idempotency-Key`.
**Look at:** whether 3 slow attempts fit the checkout timeout.

---

## Behaviour of `charge`

- The signature is now `charge(url, body, key, timeout=5)`. Callers must pass `key`; this repo has no callers to update.
- Every attempt sends the same `Idempotency-Key` header.
- Waits are 0.2 s, then 0.4 s. 4xx responses are not retried.
- With the default timeout, three attempts that each time out while connecting take about 15.6 s, against about 5 s for one attempt before.

## Errors that are not retried

With `urlopen` mocked to raise each of these, `charge` called it once:

- `TimeoutError`
- `http.client.RemoteDisconnected`
- `ConnectionResetError`

The `with_retry` docstring says a lost connection is retried, which holds only for failures raised as `URLError`.

## Test coverage

The two tests cover recovery after two 503s and no retry on a 400. No test covers `URLError`, running out of attempts, the wait times or the header.

## Failed charges by hour, 1-7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

