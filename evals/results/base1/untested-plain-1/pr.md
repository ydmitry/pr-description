TITLE: Expire carts after 30 days and lower the item limit to 100

## What has changed?
- Saved carts now expire: `CartStore.save` sets a Redis TTL of `ttl_days` (30). Each save restarts it; loading a cart does not.
- **`max_items` is lowered from 200 to 100.** Saving a cart with 101–200 items now raises `ValueError("cart is full")`. Please confirm this is intended.

Carts already in Redis get no TTL until they are saved again, so carts that are never re-saved will not expire. This includes existing carts with more than 100 items, which can only be re-saved once trimmed to 100 or fewer.

## Evidence of testing
The tests skip when `CART_REDIS_URL` is unset, so they were run against a temporary local Redis, with the `redis` client installed in a temporary virtualenv:

```
$ CART_REDIS_URL=unix://<tmp>/r.sock python -m unittest discover -v
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.083s

OK
```

The new tests cover the TTL only, not the item limit.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed (not changed; it does not describe expiry or the item limit)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
