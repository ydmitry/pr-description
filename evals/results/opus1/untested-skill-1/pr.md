TITLE: Expire carts 30 days after their last save

## What has changed?

A cart now expires 30 days after it was last saved; each save restarts the 30 days.

**Why:** carts were never deleted, so the cart Redis reached 91% memory on 3 December and paged on-call twice (#212).
**Not in scope:** old carts already in Redis stay until #219 removes them.
**Risk:** the branch also halves `max_items` from 200 to 100, with no reason given, so saving a cart of 101 to 200 items now fails.
**Verified:** both expiry tests pass against a local Redis.
**Not verified:** no test covers the new item limit.
**Look at:** whether the `max_items` change in `cart/settings.py` is intended.

## Evidence of testing

`python3 -m unittest discover -s tests -t . -v`, with `CART_REDIS_URL` set to a temporary local Redis:

```
test_saved_cart_has_a_ttl ... ok
test_saving_again_restarts_the_ttl ... ok

Ran 2 tests in 0.098s
OK
```

Without `CART_REDIS_URL` both tests are skipped and the run still reports `OK`. After the run, `redis-cli ttl cart:t1` returned `2592000` seconds, which is 30 days.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed (not changed: it mentions neither expiry nor the item limit)

🤖 Generated with [Claude Code](https://claude.com/claude-code)

