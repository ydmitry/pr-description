TITLE: Expire carts 30 days after last save; limit carts to 100 items

## What has changed?
Carts now expire 30 days after their last save, and the item limit drops from 200 to 100.

**Why:** abandoned carts filled Redis to 91% and paged on-call twice (#212). The lower limit's reason is not stated.
**Not in scope:** carts already stored get no expiry unless saved again (cleanup: #219).
**Risk:** an existing cart with over 100 items still loads, but saving it with over 100 fails.
**Verified:** both expiry tests passed against a local Redis.
**Not verified:** no test covers the new limit.
**Look at:** whether halving the limit belongs in this change.

## Evidence of testing
`CART_REDIS_URL=redis://127.0.0.1:6399/0 python -m unittest discover -v`, with a temporary local Redis:

```
test_saved_cart_has_a_ttl ... ok
test_saving_again_restarts_the_ttl ... ok
Ran 2 tests
OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

---

### Existing carts, checked by hand on the same Redis

| Case | Result |
|---|---|
| Newly saved cart | TTL 2592000 s (30 days) |
| Cart stored without expiry, then loaded | TTL -1 (still never expires) |
| Stored cart of 150 items, saved with 149 | `ValueError: cart is full` |

Loading does not restart the 30 days; only saving does.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

