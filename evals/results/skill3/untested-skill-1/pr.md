TITLE: Expire carts after 30 days and cap them at 100 items

## What has changed?
Saved carts now expire 30 days after their last save, and the cart limit drops from 200 items to 100.

**Why:** abandoned carts filled Redis to 91% and paged on-call twice (#212). No reason is stated for the lower limit.
**Not in scope:** carts already in Redis get no expiry unless saved again; deleting them is #219.
**Risk:** an existing cart with more than 100 items can still be loaded, but saving it raises `ValueError`, even after removing a few.
**Verified:** both expiry tests passed against a temporary local Redis.
**Not verified:** the 100-item limit has no test.
**Look at:** whether halving `max_items` in `cart/settings.py` is intended.

## Evidence of testing
`python3 -m unittest discover -s tests -t . -v`, with `CART_REDIS_URL` pointing at a temporary local Redis:

```
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.088s

OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

🤖 Generated with [Claude Code](https://claude.com/claude-code)

