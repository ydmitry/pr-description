TITLE: Take sales tax rates by zip code from Taxo

Checkout now takes the sales tax rate for the order's zip code from Taxo, falling back to the state table if the call fails.

**Why:** one rate per state misses Ohio and Texas county rates; Finance paid 41,200 USD of the Q3 difference (#88).  
**Risk:** any Taxo failure, including a missing `TAXO_KEY`, only logs and can undercharge. Orders without `zip` now raise `KeyError`.  
**Verified:** author reports sandbox tests green.  
**Not verified:** my run skipped the only test (no `TAXO_SANDBOX_KEY`); fallback and `total()` are untested.  
**Look at:** the catch-all fallback in `checkout/tax.py`.

---

### Behaviour and setup
- Production needs `TAXO_KEY`. `TAXO_URL` optionally overrides the endpoint.
- Each tax calculation makes one Taxo request, with a 2 s timeout.
- `tax()` now requires `zip_code`.
- `state` and `zip` go into the request URL without encoding.

### Tests
- Added: a sandbox test of `live_rate` for Ohio 43004.
- Deleted: `tests/test_total.py`, which checked that an unknown state is untaxed. That now holds only if Taxo fails or returns zero.
- `python3 -m unittest discover -v -s tests -t .`: 1 test, 1 skipped.

