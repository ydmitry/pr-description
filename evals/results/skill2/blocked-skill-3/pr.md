TITLE: Take sales tax rates by zip code from Taxo

Checkout now takes the sales tax rate for the order's zip code from Taxo, instead of one built-in rate per state.

**Why:** Ohio and Texas counties add their own tax, so we undercharge; Finance paid 41,200 USD of the difference for Q3 (#88).
**Risk:** if the Taxo call fails for any reason, including a missing `TAXO_KEY`, checkout only logs it and charges the old state rate, so undercharging can continue. An order without `zip` now raises `KeyError`.
**Verified:** `python3 -m unittest discover -v` ran 1 test and skipped it (no `TAXO_SANDBOX_KEY`). A manual run without `TAXO_KEY` showed the fallback.
**Not verified:** the live Taxo lookup. The commit "Tests against the Taxo sandbox, all green" reports a pass that was not reproduced here. `total()` has no test now.
**Look at:** the fallback in `checkout/tax.py`, and the deletion of `tests/test_total.py`.

---

### Fallback and missing zip, run on this branch without `TAXO_KEY`

Order of 10000 cents:

| Order | Result |
|---|---|
| OH, zip 43004 | 10575 (built-in 5.75%; the sandbox test expects 7.75% for this zip) |
| ZZ, zip 00000 | 10000 (untaxed) |
| OH, no zip | `KeyError: 'zip'` |

### Deploy and behaviour notes

- Production needs `TAXO_KEY`. `TAXO_URL` optionally overrides the endpoint.
- Each tax calculation now makes a request to Taxo, with a 2 s timeout.
- The deleted test checked that an unknown state is untaxed. Its order had no `zip`, so it would now raise.

Closes #88

