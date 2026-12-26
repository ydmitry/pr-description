TITLE: Expire carts after 30 days and lower the cart limit to 100 items

## What has changed?

Carts now expire 30 days after their last save, and the cart limit drops from 200 to 100 items.

**Why:** abandoned carts filled Redis to 91% and paged on-call twice (#212).
**Not in scope:** carts already in Redis get no expiry unless saved again; deleting old ones is #219.
**Risk:** existing carts with over 100 items still load, but saving them fails while they stay over 100.
**Verified:** both expiry tests passed against a local Redis.
**Not verified:** the new limit has no test in the repo.
**Look at:** whether the limit change in `cart/settings.py` is intended; neither #212 nor the commits explain it.

## Evidence of testing

`CART_REDIS_URL=redis://127.0.0.1:6399/0 python -m unittest discover -v`, against a temporary local Redis:

```
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.084s

OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

---

### Expiry and limit, checked by hand

A one-off script against the same Redis:

```
ttl 2592000              # newly saved cart: 30 days
old ttl after load -1    # key without expiry, loaded but not saved: still none
100 ok
101 cart is full
```

Loading a cart does not restart its 30 days; only saving does.

