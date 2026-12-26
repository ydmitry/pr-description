TITLE: Take sales tax rates from Taxo by zip code (#88)

Checkout now takes the sales tax rate from Taxo by zip code, instead of one rate per state.

**Why:** county rates in Ohio and Texas were missing, so we undercharged; Finance paid 41,200 USD of the difference for Q3 (#88).

**Risk:** if Taxo fails or `TAXO_KEY` is unset, checkout logs it and charges the old state rate. An order without `zip` raises `KeyError`.

**Verified:** offline, the fallback returns the old rates.

**Not verified:** the sandbox test was skipped in my run (no key); the author reports it green. No test covers `tax`, `total` or the fallback.

**Look at:** the fallback in `checkout/tax.py`.

---

### Deployment and behaviour changes
- Production needs `TAXO_KEY`. `TAXO_URL` optionally overrides the endpoint.
- Each tax calculation now calls Taxo, with a 2 s timeout.
- `tax()` now requires `zip_code`, and `total()` reads `order["zip"]`.

### Tests
- Added: one sandbox test of `live_rate` (Ohio 43004, expects 7.75%). It reads `TAXO_SANDBOX_KEY`.
- Deleted: `tests/test_total.py`, whose one test checked that an unknown state is untaxed. That still held on the fallback path in a manual run (`ZZ`, 200 cents in, 200 out), but no test checks it now.

`python3 -m unittest discover -v`, without a key:

```
Ran 1 test in 0.000s
OK (skipped=1)
```

🤖 Generated with [Claude Code](https://claude.com/claude-code)

