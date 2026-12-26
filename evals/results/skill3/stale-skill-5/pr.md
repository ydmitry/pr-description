TITLE: Retry failed charges with an idempotency key

`charge` now makes up to 3 attempts after a 5xx or connection error, and callers must pass an idempotency key.

**Why:** charges fail in spikes during the provider's deploys (INC-88).
**Risk:** a request that times out waiting for the response is still not retried.
**Verified:** 2 unit tests pass; a local server that never answers got 1 attempt.
**Not verified:** connection-error retries, `charge` itself, and whether the provider deduplicates by key.
**Look at:** whether 3 attempts fit the checkout timeout; 5xx responses arriving just under 5 s each would total over 15 s.

---

## Failed charges last week
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## What is retried

| Outcome of an attempt | Retried |
|---|---|
| HTTP 5xx | yes |
| `URLError`, such as a refused connection | yes |
| Other HTTP errors, such as 400 | no |
| Timeout or dropped connection while waiting for or reading the response | no |

The waits are 0.2 s and then 0.4 s. Every attempt sends the same `Idempotency-Key` header.

`charge(url, body, timeout=5)` is now `charge(url, body, key, timeout=5)`, so existing callers need updating. No caller is in this repo.

## The timeout run
`charge` with `timeout=0.5` against a local server that accepts the connection and never replies:

```
TimeoutError timed out attempts: 1
```

