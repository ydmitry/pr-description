TITLE: Take sales tax rates by zip code from Taxo

Checkout now takes the sales tax rate for the order's zip code from Taxo, instead of using one rate per state.

**Why:** Ohio and Texas counties add their own rates, so we undercharge; Finance paid 41,200 USD of the difference for Q3 (#88).
**Risk:** if the Taxo call fails or `TAXO_KEY` is unset, checkout only logs it and charges the old state rate (0 for states not in the table). Orders without `zip` now raise `KeyError`.
**Verified:** locally, with no `TAXO_KEY`, a 10000-cent Ohio order totals 10575 (the state rate), and the same order without `zip` raises `KeyError`.
**Not verified:** the live rate path. The one Taxo test was skipped in my run (no `TAXO_SANDBOX_KEY`); the last commit says the sandbox tests were "all green", and the author reports the branch as tested.
**Look at:** the catch-all fallback in `checkout/tax.py`, and the deleted `tests/test_total.py`.

---

### Behaviour changes in detail
- `tax()` now requires `zip_code`; `total()` reads it from `order["zip"]`.
- Each tax calculation makes a request to Taxo (2 s timeout), sending the state and zip code.
- The URL defaults to `https://api.taxo.example/v2/rate` and can be overridden with `TAXO_URL`. Production reads the key from `TAXO_KEY`; the test reads `TAXO_SANDBOX_KEY`.

### Tests
- Added `tests/test_tax.py`: checks that the sandbox returns 0.0775 for Ohio 43004. `python3 -m unittest discover`: 1 test, 1 skipped.
- Deleted `tests/test_total.py`, which checked that an unknown state (`ZZ`) is untaxed. No test now covers `total()` or the fallback.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

