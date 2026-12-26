TITLE: Expire carts 30 days after last save; lower item limit to 100

## What has changed?
Saved carts now expire 30 days after their last save, and the cart limit drops from 200 items to 100.

**Why:** abandoned carts filled Redis to 91% on 3 December and paged on-call twice (#212).
**Not in scope:** deleting carts already in Redis (#219); they get no expiry unless saved again.
**Risk:** saving a cart with 101–200 items now raises `cart is full`; no reason for the lower limit is stated.
**Not verified:** the new limit has no test.
**Look at:** whether the limit change in `cart/settings.py` is intended.

## Evidence of testing
**Verified:** both expiry tests passed on a temporary local Redis.

```
$ CART_REDIS_URL=unix://<temp>/r.sock python -m unittest discover -v
test_saved_cart_has_a_ttl ... ok
test_saving_again_restarts_the_ttl ... ok
Ran 2 tests in 0.100s
OK
```

Without `CART_REDIS_URL` both tests are skipped and the run still reports `OK`. The tests check that a TTL is set and restarted by a save, not that it is 30 days.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

🤖 Generated with [Claude Code](https://claude.com/claude-code)

