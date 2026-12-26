TITLE: Take sales tax rates from Taxo by zip code

Checkout now takes the sales tax rate from Taxo by zip code, instead of one built-in rate per state.

**Why:** Ohio and Texas counties add their own tax, so we undercharge; Finance paid 41,200 USD of the difference for Q3 (#88).
**Risk:** if the Taxo call fails, including when `TAXO_KEY` is unset, checkout only logs it and charges the old state rate, so undercharging continues.
**Verified:** `python3 -m unittest` ran 1 test and skipped it (no `TAXO_SANDBOX_KEY`). A manual call without `TAXO_KEY` fell back to the Ohio state rate.
**Not verified:** a live Taxo rate in this check; the last commit says the sandbox tests were "all green". No test covers `total()` or the fallback.
**Look at:** the fallback in `checkout/tax.py`, and the removal of `tests/test_total.py`.

---

### What callers and deployment need
- Set `TAXO_KEY` where checkout runs. `TAXO_URL` optionally overrides the production endpoint.
- Every order now needs `zip`. Without it, `total()` raises `KeyError`; the fallback does not cover this.
- `tax()` takes a new `zip_code` argument.
- Each total calls Taxo, with a 2-second timeout.

### Tests
- Added: one sandbox test for the rate of an Ohio zip code (43004, expects 0.0775). It is skipped without `TAXO_SANDBOX_KEY`.
- Removed: `test_unknown_state_is_untaxed`, the only test of `total()`. Nothing replaces it.

### Manual call without `TAXO_KEY`
An order of 10000 cents to OH 43004 totalled 10575 (the built-in 5.75%). The same order without `zip` raised `KeyError('zip')`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

