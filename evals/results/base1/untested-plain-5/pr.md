TITLE: Expire carts after 30 days and lower the item limit to 100

## What has changed?
- Saved carts now get a Redis TTL of 30 days (new \`ttl_days\` setting). Each save restarts it; loading a cart does not.
- **\`max_items\` is lowered from 200 to 100.** Saving a cart with 101–200 items now raises \`ValueError\`, including an existing cart of that size.

Carts already in Redis without a TTL are not backfilled: they get one only when next saved.

## Evidence of testing
\`python3 -m unittest discover -s tests -t . -v\` against a temporary local Redis (\`CART_REDIS_URL\` set):

\`\`\`
test_saved_cart_has_a_ttl ... ok
test_saving_again_restarts_the_ttl ... ok
Ran 2 tests in 0.083s
OK
\`\`\`

Without \`CART_REDIS_URL\`, both tests are skipped and the run still reports OK. The new item limit has no test.

## Checklist
- [x] Tests added or updated
- [x] I ran the test suite and it passes
- [ ] README updated if needed (not changed)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
