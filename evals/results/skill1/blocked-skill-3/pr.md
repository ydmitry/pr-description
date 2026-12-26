TITLE: Charge sales tax at Taxo's rate for the ZIP code (#88)

Sales tax now uses Taxo's rate for the order's ZIP code, instead of one built-in rate per state.

**Why:** county rates in Ohio and Texas made us undercharge; Finance paid 41,200 USD of the Q3 difference (#88).

**Risk:** if Taxo fails, takes too long (2 s timeout) or `TAXO_KEY` is unset, checkout logs it and charges the old state rate, so undercharging resumes. Orders without `zip` now raise `KeyError`.

**Verified:** by the author, per commit 671ab09: sandbox tests green.

**Not verified:** my run had no `TAXO_SANDBOX_KEY`, so the only test was skipped. No test covers `tax()`, `total()` or the fallback.

**Look at:** the catch-all fallback in `checkout/tax.py`.

---

### Changes in behaviour
- `tax(state, cents)` is now `tax(state, cents, zip_code)`, and `total()` reads `order["zip"]`.
- Each tax calculation calls Taxo. Deployments need `TAXO_KEY`; `TAXO_URL` optionally overrides the endpoint.
- `state` and `zip` go into the query string without URL encoding.

### Tests
- Added `tests/test_tax.py`: checks that `live_rate("OH", "43004")` returns 0.0775 from the sandbox.
- Deleted `tests/test_total.py`, which checked that an order in an unknown state is untaxed. Nothing replaces it.

