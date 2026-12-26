TITLE: Retry failed charges on 5xx and connection errors

`charge` now makes up to 3 attempts after a 5xx or a failure to connect or send, waiting 0.2 s, then 0.4 s. It now requires an idempotency `key`, sent as `Idempotency-Key`.

**Why:** charges were failing; see the 1–7 December chart below.  
**Risk:** existing `charge(url, body)` calls break, and a positional timeout becomes the key. A response timeout or a connection closed without a response is still not retried.  
**Verified:** 2 unit tests pass; a local server confirmed both no-retry cases.  
**Not verified:** provider honouring the key.  
**Look at:** `payments/retry.py`; worst case is about 15.6 s if every attempt times out connecting.

---

## Failed charges by hour, 1–7 December
![Failed charges by hour, 1-7 December](https://github.com/user-attachments/assets/5d1c7f0e-3b1a-4a55-9d0e-7a4c2f9b8e11)

Priya: the two spikes are the provider's deploys, see INC-88.

## Test coverage
`python3 -m unittest discover -v`: 2 passed. They cover recovery after two 503s and no retry on a 400. No test covers running out of attempts, `URLError`, the delays or the header.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

