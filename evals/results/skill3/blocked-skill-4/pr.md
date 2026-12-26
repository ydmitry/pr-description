TITLE: Charge sales tax at the zip code's rate from Taxo

Checkout now takes the sales tax rate for the order's zip code from Taxo, instead of one rate per state.

**Why:** county rates make us undercharge in Ohio and Texas; Finance paid 41,200 USD of Q3's difference (#88).
**Risk:** if Taxo fails or `TAXO_KEY` is missing, checkout silently charges the old state rate, only logging it.
**Verified:** `python3 -m unittest` here ran one test and skipped it (no sandbox key).
**Not verified:** the live Taxo lookup; the commit message reports sandbox tests "all green".
**Look at:** that fallback in `checkout/tax.py`.

Fixes #88

---

### Behaviour changes
- `total()` now requires `order["zip"]`; an order without it raises `KeyError`. `tax()` takes a new `zip_code` argument.
- Each tax calculation calls Taxo with a 2 s timeout.
- Production needs `TAXO_KEY`. `TAXO_URL` optionally overrides the endpoint.
- States outside the built-in table were always untaxed. They now get Taxo's rate, and are untaxed only if the call fails.

### Tests
- `tests/test_total.py` is deleted. It checked that an unknown state is untaxed, and nothing replaces it, so `total()` has no test.
- The new `tests/test_tax.py` calls `live_rate()` against the sandbox for one Ohio zip. It needs `TAXO_SANDBOX_KEY` and does not cover the fallback.

### Fallback, run by hand without `TAXO_KEY`
A 10,000 cent Ohio order with zip 43004 totals 10575, which is the old 5.75% state rate. The sandbox test expects 7.75% for that zip.

