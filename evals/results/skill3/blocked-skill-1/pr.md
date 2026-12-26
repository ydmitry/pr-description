TITLE: Take sales tax rates by zip code from Taxo

Checkout now takes the sales tax rate for the order's zip code from Taxo, so county rates are included.

**Why:** one rate per state undercharges; Finance paid 41,200 USD of the difference for Q3 (#88).
**Risk:** if Taxo fails or `TAXO_KEY` is unset, checkout only logs it and charges the old state rate.
**Verified:** the branch's one test was skipped here (no `TAXO_SANDBOX_KEY`).
**Not verified:** the Taxo call; the "all green" sandbox run is the commit message's and author's report.
**Look at:** the deleted `tests/test_total.py`, which fails on this branch with `KeyError: 'zip'`.

---

### Behaviour changes
- `total()` now requires `order["zip"]`, and `tax()` takes a third argument, `zip_code`. An order without a zip raises `KeyError` before the fallback can apply.
- Deployment needs `TAXO_KEY`. `TAXO_URL` optionally overrides the default `https://api.taxo.example/v2/rate`.
- Each tax calculation calls Taxo with the state and zip, with a 2 s timeout. Neither value is URL-encoded.

### Tests run on this branch
`python3 -m unittest discover -v`:
```
test_county_rate (tests.test_tax.LiveRates.test_county_rate) ... skipped 'needs TAXO_SANDBOX_KEY'
Ran 1 test in 0.000s
OK (skipped=1)
```
That test covers `live_rate()` only, not `tax()`, `total()` or the fallback.

### Deleted test
`test_unknown_state_is_untaxed` was removed. Run from `main` against this branch, it fails:
```
KeyError: 'zip'
```
Its order has no zip. No test of `total()` replaces it.

### Fallback without a key
With `TAXO_KEY` unset, a 10000-cent Ohio order (zip 43004) totals 10575, the 5.75% state rate. The branch's sandbox test expects 7.75% for that zip.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

