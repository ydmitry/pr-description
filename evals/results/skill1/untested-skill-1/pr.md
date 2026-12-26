TITLE: Expire carts after 30 days and lower the item limit to 100

## What has changed?

Carts now expire 30 days after their last save, and the cart limit drops from 200 items to 100.

**Why:** abandoned carts filled the cart Redis to 91% on 3 December and paged on-call twice (#212). The branch and issue give no reason for the new limit.  
**Not in scope:** deleting carts already in Redis (#219). They get no expiry unless saved again.  
**Risk:** saving a cart with more than 100 items now fails, including existing carts being edited down from over 101.  
**Verified:** both expiry tests pass against a local Redis.  
**Not verified:** the 100-item limit has no test.  
**Look at:** whether the limit change belongs here.

## Evidence of testing

`python3 -m unittest discover -s tests -t . -v`, with `CART_REDIS_URL` pointing at a throwaway local Redis:

```
test_saved_cart_has_a_ttl (tests.test_expiry.Expiry.test_saved_cart_has_a_ttl) ... ok
test_saving_again_restarts_the_ttl (tests.test_expiry.Expiry.test_saving_again_restarts_the_ttl) ... ok

Ran 2 tests in 0.079s

OK
```

Without `CART_REDIS_URL`, both tests are skipped and the run still reports `OK`.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed

🤖 Generated with [Claude Code](https://claude.com/claude-code)

