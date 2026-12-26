TITLE: Take sales tax rates from Taxo by zip code

Checkout now takes the sales tax rate for the order's zip code from Taxo, and uses the old state table if that call fails.

**Why:** one rate per state undercharges where counties add their own; Finance paid 41,200 USD of the difference for Q3 (#88).
**Risk:** any Taxo failure, including a missing `TAXO_KEY`, only logs and silently undercharges as before.
**Verified:** `python3 -m unittest` here: 1 test, skipped (no `TAXO_SANDBOX_KEY`).
**Not verified:** the Taxo call; the author reports it tested, and commit b16f4d8 says green.
**Look at:** the fallback, and the deleted `tests/test_total.py`.

---

### Fallback
Run without `TAXO_KEY`, a 10000-cent order for OH 43004 totals **10575**. At the 7.75% that the sandbox test expects for that zip, it would be 10775.

### Deleted test and the new `zip` field
`tests/test_total.py` (unknown state is untaxed) is removed and nothing replaces it, so `total()` and the fallback have no test. `total()` now requires `order["zip"]`: the deleted test's order, which has none, raises `KeyError: 'zip'`.

### Before deploy
Set `TAXO_KEY`. `TAXO_URL` overrides the default production endpoint.

Closes #88

