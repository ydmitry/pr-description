TITLE: Expire carts after 30 days and cap them at 100 items

## What has changed?

Carts now expire 30 days after their last save, and the cart limit drops from 200 items to 100.

**Why:** abandoned carts filled Redis to 91% on 3 December and paged on-call twice (#212).
**Not in scope:** carts already in Redis get no expiry unless saved again; deleting them is #219.
**Risk:** carts with 101–200 items still load, but saving them with over 100 fails.
**Verified:** both expiry tests passed against a local Redis.
**Look at:** the lower limit in `cart/settings.py`; neither the commits nor #212 explains it.

## Evidence of testing

`python -m unittest discover -s tests -t . -v`, with `CART_REDIS_URL` set to a throwaway local Redis:

```
test_saved_cart_has_a_ttl ... ok
test_saving_again_restarts_the_ttl ... ok
Ran 2 tests in 0.099s
OK
```

Without `CART_REDIS_URL` both tests are skipped and the run still reports `OK`.

A separate script against the same kind of server showed:

| Case | Result |
|---|---|
| TTL after save | 2592000 s (30 days) |
| TTL set to 100 s, then `load` | stays 100 s: reading does not extend it |
| Key written without expiry | TTL -1 (never expires) |
| Save 100 items | saved |
| Save 101 items | `cart is full` |

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

