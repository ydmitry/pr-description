TITLE: Take sales tax rates from Taxo by zip code

Checkout now takes the sales tax rate for the order's zip code from Taxo, instead of one built-in rate per state.

**Why:** we undercharge where counties add their own tax (Ohio, Texas); Finance paid 41,200 USD of the difference for Q3 (#88).
**Risk:** if Taxo fails or `TAXO_KEY` is unset, checkout only logs it and charges the old state rate (0 for states not in the table), so undercharging can continue unnoticed.
**Verified:** on this branch without a key, the one test was skipped; a $100 Ohio order fell back to $105.75.
**Not verified:** the Taxo call. The last commit says the sandbox tests were "all green" and the author says it is tested; I could not rerun it without `TAXO_SANDBOX_KEY`.
**Look at:** the fallback in `checkout/tax.py`, and the deleted `tests/test_total.py`.

---

### What else changes for callers and deployment
- `tax()` now requires `zip_code`, and `total()` raises `KeyError` for an order without `zip`.
- Production needs `TAXO_KEY`. `TAXO_URL` optionally overrides the endpoint.
- Each tax calculation makes a request to Taxo with a 2 s timeout.

### Test coverage
- The new `tests/test_tax.py` calls only `live_rate()`, against the sandbox (Ohio 43004, expects 0.0775). It is skipped without `TAXO_SANDBOX_KEY`.
- `tests/test_total.py` is deleted. It checked that an unknown state is untaxed, and was the only test of `total()`. No test now covers `total()` or the fallback.

### Output without a key
```
test_county_rate (tests.test_tax.LiveRates.test_county_rate) ... skipped 'needs TAXO_SANDBOX_KEY'
Ran 1 test in 0.000s
OK (skipped=1)
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)

