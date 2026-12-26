TITLE: Expire carts after 30 days and cap them at 100 items

## What has changed?

Saved carts now expire 30 days after their last save, and the cart limit drops from 200 items to 100.

**Why:** abandoned carts pushed Redis to 91% memory on 3 December and paged on-call twice (#212). No reason is recorded for the lower limit.

**Not in scope:** deleting carts already in Redis (#219). They get no expiry unless saved again.

**Risk:** saving a cart with 101–200 items now raises `ValueError("cart is full")`, including one stored before this change.

**Verified:** both expiry tests pass against a local Redis.

**Not verified:** the item limit has no test.

**Look at:** whether `max_items: 100` in `cart/settings.py` is intended.

## Evidence of testing

`python3 -m unittest discover -v`, with `CART_REDIS_URL` pointing to a throwaway local Redis:

```
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.089s

OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

🤖 Generated with [Claude Code](https://claude.com/claude-code)

