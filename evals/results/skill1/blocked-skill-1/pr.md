TITLE: Charge sales tax at the zip code's rate from Taxo

Checkout now takes the tax rate for the order's zip code from Taxo, instead of one rate per state.

**Why:** county rates make us undercharge; Finance paid 41,200 USD of the difference for Q3 (#88).  
**Risk:** any Taxo failure, including a missing `TAXO_KEY`, only logs and charges the old state rate. Orders now need `zip`.  
**Verified:** Sam's commit reports sandbox tests green; my run skipped the only test (no `TAXO_SANDBOX_KEY`).  
**Not verified:** fallback and `total()` have no test; `tests/test_total.py` is deleted.  
**Look at:** whether silently undercharging on failure is acceptable.

---

## Behaviour details

- Each `tax()` call makes a request to `TAXO_URL` (default: Taxo production) with a 2 s timeout, sending state and zip. Neither is URL-encoded.
- `tax()` now takes `zip_code`. An order without `zip` raises `KeyError` in `total()`, before the fallback applies.
- The deleted test checked that an unknown state (`ZZ`) is untaxed. The fallback still uses 0 for unknown states, but a rate returned by Taxo takes precedence.
- The remaining test calls `live_rate` for Ohio 43004 against the sandbox and expects 0.0775.

Closes #88

🤖 Generated with [Claude Code](https://claude.com/claude-code)

