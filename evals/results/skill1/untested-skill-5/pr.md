TITLE: Expire carts after 30 days and cap them at 100 items

## What has changed?

Saved carts now expire 30 days after their last save, and the cart limit drops from 200 items to 100.

**Why:** abandoned carts are never deleted; cart Redis hit 91% memory on 3 December and paged on-call twice (#212).

**Not in scope:** deleting carts already in Redis (#219). They get no expiry unless saved again.

**Risk:** saving a cart with more than 100 items now raises `cart is full`, even when items are being removed from an existing larger cart. Neither #212 nor the commit messages explain the lower limit.

**Verified:** both expiry tests pass against a local Redis.

**Not verified:** the 100-item limit has no test.

**Look at:** `max_items` in `cart/settings.py`: is the cut intended?

## Evidence of testing

`python3 -m unittest -v`, with `CART_REDIS_URL` pointing at a throwaway local Redis:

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

