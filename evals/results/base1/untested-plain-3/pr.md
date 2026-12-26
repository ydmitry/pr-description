TITLE: Expire carts after 30 days and lower the item limit to 100

## What has changed?
- Saved carts now expire: `CartStore.save` sets a TTL of `ttl_days` (30) on the Redis key, and each save restarts it. Loading a cart does not.
- **The maximum cart size drops from 200 to 100 items** (`max_items`). Saving a cart with 101-200 items now raises `ValueError("cart is full")`, including carts already stored at that size.
- Carts already in Redis get no TTL until they are next saved, so abandoned ones will not expire.

## Evidence of testing
`python3 -m unittest discover -s tests -t . -v`, run at 672e8cc in a temporary virtualenv with the `redis` client, against a temporary local Redis (`CART_REDIS_URL`):

```
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.085s
OK
```

Without `CART_REDIS_URL` both tests are skipped and the run still reports OK. The new limit of 100 has no test.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed (not updated)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
