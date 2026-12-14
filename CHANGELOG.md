# Changelog

## v1.1.0 - 2026-12-14

- Added `examples/bond_lookup_and_issuer.py`: resolve a bond or issuer name
  to its slug, pull bond detail, issuer mutual fund exposure, and named
  bank lender exposure - covers the new `/bonds` and `/bond-issuers` API
  surface.
- Data-coverage table: added NSDL/CDSL + rating agencies (bond instrument
  master, public credit ratings).
- Title/description updated to mention bonds alongside mutual funds and
  stocks.

## v1.0.0 - 2026-10-28

Initial release.

- 6 runnable examples covering the core Punji Data API surface: fund resolve,
  risk/rolling returns, SIP returns, 2-3 fund compare, stock resolve + recent
  bulk/block deals, category-level industry fund flows.
- Shared `_client.py` helper (auth header, base URL, JSON parsing).
- README with quickstart (curl + Python), a real sample response, and a
  data-coverage table (AMFI/NSE/BSE, nightly refresh).
- MIT license.
