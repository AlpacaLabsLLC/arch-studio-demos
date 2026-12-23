# Answer Key: Demo 04 (`04-vendor-quote-check-and-bid-leveling`)

Expected deterministic findings and normalized bid-leveling totals for the untouched `sandbox/` folder. Every finding ID below matches `scripts/verify_quotes.py` 1-to-1.

## Normalized Bid-Leveling Summary

| Vendor | Stated Total | Math-Corrected Total | Qty-Normalized Total | Freight | Union Install | Lead Time | Status |
|--------|--------------|----------------------|----------------------|---------|---------------|-----------|--------|
| **Apex Interiors** | `$87,620.00` | `$88,520.00` (`+$900.00`) | `$92,000.00` (`+$3,480.00` for 6 chairs) | YES | **NO (EXCLUDED)** | `8` weeks | Non-conforming (qty, math, excluded union install) |
| **Meridian Furnishings** | `$92,300.00` | `$92,300.00` | `$92,300.00` | YES | YES | **OMITTED** | Non-conforming (unapproved `LH-CH-409`, missing lead time) |
| **Hudson Contract** | `$97,960.00` | `$97,960.00` | `$97,960.00` | YES | YES | `9` weeks | Conforming base bid (1 open `TBD` trim cell) |

Note: Apex's `$92,000.00` normalized subtotal is **not** apples-to-apples with Hudson's `$97,960.00` until Apex provides a firm lump-sum price for union delivery and inside installation. Do not invent an allowance.

## Planted Discrepancies

| Finding ID | Vendor | Item | Planted Issue | Expected Resolution |
|------------|--------|------|---------------|---------------------|
| `BID-QTY-01` | Apex Interiors | `PKG-01` | Quantity shortfall: quoted `42` of `LH-CH-402` vs. required `48` (`-6` units; `+$3,480.00` at `$580.00/unit`). | Re-quote full `48` units before comparing totals. |
| `BID-MATH-01` | Apex Interiors | `PKG-02` | Line-extension arithmetic error: `24 * $890.00 = $21,360.00`, stated `$20,460.00` (`-$900.00` understatement). | Correct line total to `$21,360.00`. |
| `BID-EXCL-01` | Apex Interiors | Package (`PKG-01`-`PKG-05`) | Union delivery/installation excluded (`union_install_included = NO`); footnote on `PKG-05` states T&M billing separate. | Request firm union delivery/install price before award. |
| `BID-SUB-01` | Meridian Furnishings | `PKG-01` | Unapproved SKU substitution: quoted `LH-CH-409` (near-match) instead of approved `LH-CH-402`. | Reject substitution or request written variance + re-quote `LH-CH-402`. |
| `BID-SIL-01` | Meridian Furnishings | Package (`PKG-01`-`PKG-05`) | Omitted lead time (blank `lead_time_weeks` cell across all 5 rows; silence trap). | Require written lead-time commitment (`<= 10` weeks); do not guess. |
| `BID-TBD-01` | Hudson Contract | `PKG-04` | Open `TBD` cell on `trim_status` for acoustic phone booth (`LH-PB-301`). | Confirm trim selection and whether cost/lead time changes after sample sign-off. |
