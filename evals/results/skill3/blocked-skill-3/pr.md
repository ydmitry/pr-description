TITLE: Take sales tax rates from Taxo by zip code

Checkout now takes the sales tax rate from Taxo by zip code, instead of one rate per state.

**Why:** county rates make us undercharge in Ohio and Texas; Finance paid 41,200 USD for Q3 (#88).
**Risk:** if Taxo fails or `TAXO_KEY` is unset, checkout only logs it and undercharges as before.
**Verified:** without a key, an Ohio 100.00 USD order fell back to 105.75; the one test was skipped.
**Not verified:** live Taxo rates here; the author reports the sandbox tests green.
**Look at:** the silent fallback in `checkout/tax.py`.

---

### Before merging or deploying
- Production needs `TAXO_KEY`. Without it every order uses the built-in table. `TAXO_URL` optionally overrides the endpoint.
- `total()` now requires `order["zip"]`. An order without it raises `KeyError`, even though the fallback would not need the zip. No caller of `total()` is in this repo.

### Fallback behaviour
Any exception from the lookup (timeout of 2 s, HTTP error, bad response, missing key) is logged and the state table is used. States not in the table (anything but OH, TX, CA) are then charged no tax.

### Tests
- `tests/test_total.py` is deleted. It checked that an unknown state is untaxed, and nothing replaces it.
- The new `tests/test_tax.py` calls the Taxo sandbox and expects 7.75% for Ohio 43004. It is skipped without `TAXO_SANDBOX_KEY`. It covers `live_rate` only, not the fallback or `total()`.

Run on this branch with no sandbox key:

```
$ python3 -m unittest discover -v
test_county_rate ... skipped 'needs TAXO_SANDBOX_KEY'
Ran 1 test
OK (skipped=1)
```

Manual calls to `total()` with `TAXO_KEY` unset, 10000 cents:

```
OH      -> 10575  (fallback)
ZZ      -> 10000  (fallback, untaxed)
no zip  -> KeyError('zip')
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)

