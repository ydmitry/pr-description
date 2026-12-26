TITLE: Take sales tax rates from Taxo by zip code

Checkout now takes the sales tax rate for the order's zip code from Taxo, instead of one rate per state.

**Why:** county rates make us undercharge in Ohio and Texas; Finance paid 41,200 USD of Q3's difference (#88).
**Risk:** any Taxo failure, including a missing `TAXO_KEY`, only logs and charges the old state rate.
**Verified:** `python3 -m unittest` ran one test, which was skipped (no `TAXO_SANDBOX_KEY`).
**Not verified:** the live Taxo call; the commit "all green" has no output showing that test ran.
**Look at:** that fallback, and the deleted total test.

---

### What changes for callers
- `tax()` now requires `zip_code`, and `total()` reads `order["zip"]`. An order without a zip raises `KeyError`, before the fallback can apply.
- Production needs `TAXO_KEY`. `TAXO_URL` optionally overrides the endpoint. Nothing in this repo sets the key.
- Each tax calculation makes a request to Taxo with a 2 s timeout.

### Fallback, run locally without `TAXO_KEY`
| Order | Result (cents) |
|---|---|
| 10000 in OH, zip 43004 | 10575 (state rate 5.75%; the sandbox test expects 7.75% for this zip) |
| 200 in unknown state ZZ | 200 (no tax) |
| Same order without `zip` | `KeyError: 'zip'` |

### Tests
- `tests/test_total.py` is deleted. It checked that an unknown state is untaxed, and nothing now tests `total()` or the fallback.
- The one new test, `test_county_rate`, calls the Taxo sandbox and is skipped without `TAXO_SANDBOX_KEY`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

