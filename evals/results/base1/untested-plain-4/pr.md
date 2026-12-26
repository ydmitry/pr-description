TITLE: Expire saved carts after 30 days and lower the cart limit to 100 items

## What has changed?
- Saved carts now expire: `CartStore.save` sets a Redis TTL from the new `ttl_days` setting (30). Each save restarts the TTL; `load` does not.
- `max_items` is lowered from 200 to 100.
- Added `tests/test_expiry.py`, covering that a saved cart has a TTL and that saving again restarts it.

Things to check before merging:
- Carts already in Redis have no TTL and will not expire unless they are saved again. This branch has no backfill.
- Existing carts with more than 100 items can still be loaded, but saving them with more than 100 items raises `ValueError("cart is full")`.

## Evidence of testing
Run at f3c07ce against a temporary local Redis 7.2.7, with the `redis` package installed in a throwaway virtualenv:

```
$ CART_REDIS_URL=unix://<tmp>/r.sock python -m unittest discover -s tests -v
test_saved_cart_has_a_ttl (test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.079s

OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`. No test covers the new item limit.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed (no change needed)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
