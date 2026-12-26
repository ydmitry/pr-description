TITLE: Retry failed charges in the payments client

`charge` now makes up to 3 attempts on a 5xx or `URLError`, sending the same idempotency key each time.

**Why:** charges were failing, with spikes during the provider's deploys (INC-88).
**Risk:** `charge` now requires a `key` argument, so existing callers that omit it will break.
**Verified:** `python3 -m unittest discover -s tests` on this branch, 2 passed.
**Not verified:** that the provider deduplicates on `Idempotency-Key`; without that, a retry could charge twice.
**Look at:** response-read timeouts and dropped connections are still not retried.

---

## Which failures are retried

A direct run of `with_retry` with each error raised on every call:

| Error | Attempts |
|---|---|
| `URLError` | 3 |
| `TimeoutError` | 1 |
| `http.client.RemoteDisconnected` | 1 |
| `ConnectionResetError` | 1 |

A 4xx is not retried. The waits between attempts are 0.2 s and 0.4 s.

## How long a charge can take

There are 3 attempts because 5 would run longer than the checkout timeout. With the default 5 s timeout, three attempts that each time out while connecting take about 15.6 s. The timeout applies to each blocking socket operation, so it is not a hard limit on an attempt.

## Failed charges last week

![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

