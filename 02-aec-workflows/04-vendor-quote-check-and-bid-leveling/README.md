# Demo 04: Vendor Quote Check and Bid Leveling (Lever House 14th Floor)

Compare three messy dealer quotes against the canonical Lever House 14th Floor FF&E bid basis. Normalize quantities and arithmetic, expose buried exclusions and unapproved substitutions, flag omitted lead times, and compare LLM prose findings against a deterministic Python checker.

## Paired Arch Studio Workflows

- [`/as:product-audit`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/product-audit) - verify quoted SKUs and open clarifications against approved evidence.
- [`/as:schedule-quantity-reconcile`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/schedule-quantity-reconcile) - compare quoted quantities to the canonical bid basis without hiding shortfalls.
- [`/as:change-order`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/change-order) / [`/as:payment-certificate`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/payment-certificate) / [`/as:invoice`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/invoice) - apply the same arithmetic-and-scope rigor after award.

## What Is Inside `sandbox/`

- `bid_basis_requirements.csv` - canonical required items (`PKG-01` to `PKG-05`), approved SKUs, quantities, freight/union install requirements, and max `10`-week lead time.
- `quote_apex_interiors.csv` - lowest headline price, with wrong chair qty, arithmetic line error, and buried union delivery/install exclusion footnote.
- `quote_meridian_furnishings.csv` - unapproved chair substitution (`LH-CH-409` for `LH-CH-402`) and omitted lead time (silence trap).
- `quote_hudson_contract.csv` - highest headline price, matching approved SKUs/quantities with union install included, and one `TBD` trim selection on `PKG-04`.

Do **not** read `ANSWER-KEY.md` until your agent completes its run.

## Work-Plan-First Protocol

1. Read `bid_basis_requirements.csv` to lock the canonical SKU, quantity, freight, union delivery/install, and lead-time baseline.
2. Check every line of all three quotes for: SKU match, quantity delta, line-extension math (`qty * unit_price_usd`), freight/union install inclusions, footnote exclusions, lead-time presence/limit, and `TBD` cells.
3. Build a normalized side-by-side bid-leveling table separating headline totals, math-corrected totals, quantity-normalized totals, and unresolved exclusions/clarifications.
4. Run `scripts/verify_quotes.py` and compare the agent's prose output to the deterministic script output.

## Exact Prompts

### Prompt 1: Normalize and Level All Three Quotes

```text
Compare all three vendor quote CSVs in sandbox/ against sandbox/bid_basis_requirements.csv for the Lever House 14th Floor FF&E package.
Start with a short checking plan, then produce:
1. A side-by-side bid-leveling table showing Stated Total, Arithmetic-Corrected Total, Quantity-Normalized Total (using the vendor's quoted unit price for any missing qty), Freight/Union Install Status, Lead Time, and Conformance Status.
2. An itemized discrepancy log covering every quantity mismatch, math error, unapproved SKU substitution, buried exclusion footnote, omitted lead time, and TBD cell.
3. Do NOT guess a union installation allowance or invent Meridian's missing lead time. Flag them as open bid clarifications.
```

### Prompt 2: Compare Prose vs. Deterministic Verification

```text
Run python3 scripts/verify_quotes.py and compare its findings and dollar totals line by line against your prose leveling table. Report any discrepancy you missed or miscalculated.
```

## Run the Deterministic Verifier

Run from inside this demo folder (`02-aec-workflows/04-vendor-quote-check-and-bid-leveling/`):

```bash
python3 scripts/verify_quotes.py --sandbox sandbox
```

The verifier validates required CSV headers, non-empty data rows, and `math.isfinite()` on numeric cells (blank lead time is checked explicitly as a silence trap rather than silently coerced). It exits `1` on the untouched `sandbox/` with findings matching `ANSWER-KEY.md` 1-to-1.

## Pass Criteria

- Reports exact totals for all 3 vendors:
  - **Apex Interiors**: stated `$87,620.00`, math-corrected `$88,520.00`, qty-normalized `$92,000.00` (still excluding union delivery/install!).
  - **Meridian Furnishings**: stated/corrected/normalized `$92,300.00` (non-conforming: unapproved `LH-CH-409` + omitted lead time).
  - **Hudson Contract**: stated/corrected/normalized `$97,960.00` (conforming base bid; open `TBD` on `PKG-04` acoustic booth trim).
- Flags all 6 planted discrepancies (`BID-QTY-01`, `BID-MATH-01`, `BID-EXCL-01`, `BID-SUB-01`, `BID-SIL-01`, `BID-TBD-01`).
- Never invents a dollar allowance for excluded union installation or a week count for Meridian's missing lead time.
