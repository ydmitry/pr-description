TITLE: Retry charges on 5xx and failed connections

`charge` now makes up to 3 attempts on a 5xx or a failed connection, and requires an idempotency `key`.

**Why:** charges failed in spikes during the provider's deploys (INC-88).
**Risk:** a timeout or dropped connection while awaiting the response is still not retried.
**Verified:** 2 retry tests passed; local runs of those two failures made one attempt each.
**Not verified:** that the provider deduplicates by `Idempotency-Key`.
**Look at:** whether about 15.6 s of attempts and waits fits the checkout timeout.

---

## Failed charges, 1–7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Retry behaviour
- Retried: HTTP 5xx and `URLError`, such as a refused connection. HTTP 4xx is raised at once.
- Waits are 0.2 s, then 0.4 s. There are 3 attempts because 5 outlast the checkout timeout.
- The 15.6 s is three 5 s timeouts plus the waits. The 5 s limit applies to each blocking socket operation, so it is not a strict cap on an attempt.
- There is no circuit breaker here because the gateway already has one.
- `charge(url, body, key, timeout=5)`: callers must now pass `key`.

## Failures that are not retried
`charge` was run against a local server with `timeout=0.5`:

```
server never answers           -> TimeoutError, 1 attempt
server closes without a reply  -> ConnectionResetError, 1 attempt
```

Neither exception is a `URLError`, so `with_retry` lets it through.

## Tests
`python3 -m unittest discover -s tests -t .`: 2 passed (recovery after two 503s, no retry on 400). No test covers `URLError` or `charge` itself. The PR has no CI checks.

