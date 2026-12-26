TITLE: Retry failed charges up to 3 times

A charge that fails with a 5xx or cannot connect is now tried up to 3 times.

**Why:** charges fail in bursts when the payment provider deploys (INC-88).
**Not in scope:** a circuit breaker, because the gateway already has one.
**Risk:** `charge` now requires a `key` as its third argument, where `timeout` used to be, so existing callers must change.
**Verified:** `python3 -m unittest discover -s tests -t .`, 2 passed.
**Not verified:** no test covers `charge` itself, the idempotency header or giving up after 3 attempts.
**Look at:** which errors count as retryable in `payments/retry.py`.

---

## Failed charges by hour, 1-7 December

![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## What is retried, and for how long

- **Retried:** 5xx responses and failures to connect or send, after waits of 0.2 s and 0.4 s.
- **Not retried:** 4xx responses. A timeout or dropped connection while waiting for the response is not retried either: `urllib` raises those outside `URLError`, the class `with_retry` catches.
- **Time limit:** there are 3 attempts because 5 would outlast the checkout timeout. With the default 5 s timeout, three connection timeouts plus the waits take about 15.6 s.

## Changing a caller

Every attempt sends the same `Idempotency-Key` header, so the provider can recognise a repeat. The protection against charging twice depends on the provider honouring it, and on the caller using one key per charge.

```python
charge(url, body, key)             # was charge(url, body)
charge(url, body, key, timeout=3)  # was charge(url, body, 3)
```

