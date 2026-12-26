TITLE: Expire carts after 30 days and cap them at 100 items

## What has changed?
Saved carts now expire 30 days after their last save, and the cart limit drops from 200 items to 100.

**Why:** abandoned carts filled Redis to 91% and paged on-call twice (#212).  
**Not in scope:** deleting existing carts (#219); until saved again, they never expire.  
**Risk:** carts holding over 100 items still load, but saving them raises `cart is full`, even after removing some items.  
**Verified:** both expiry tests pass against a temporary local Redis.  
**Not verified:** the 100-item limit has no test.  
**Look at:** `max_items` in `cart/settings.py`: neither #212 nor the commits explain lowering it.

## Evidence of testing
`CART_REDIS_URL=unix://<temporary socket> python -m unittest discover -s tests -t . -v`

```
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.085s

OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

🤖 Generated with [Claude Code](https://claude.com/claude-code)

