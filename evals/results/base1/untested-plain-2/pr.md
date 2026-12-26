TITLE: Expire carts after 30 days and lower the item limit to 100

## What has changed?
- Saved carts now expire after 30 days (new `ttl_days` setting). Each save restarts the period; loading a cart does not.
- **The item limit drops from 200 to 100** (`max_items`). Saving a cart with 101–200 items now raises `cart is full`, including an existing cart that already has that many.

Carts already in Redis get no expiry until they are next saved. This branch has no backfill for them.

## Evidence of testing
`python3 -m unittest discover -v` against a temporary local Redis, with `CART_REDIS_URL` set:

```
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.093s

OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`. No test covers the new item limit.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed (not changed)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
