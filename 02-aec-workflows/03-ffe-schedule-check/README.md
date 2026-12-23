# Demo 03: FF&E Schedule Check (Lever House 14th Floor)

Audit a 12-item FF&E schedule against Lever House v3 standards and an offline snapshot of the **Norma product index** (`https://normaindex.com`, MCP endpoint `mcp.normaindex.com`).

> **Note on Norma**: Norma is a **read-only product index** (never a store or price book). This demo ships an offline CSV mirror (`sandbox/norma_index_snapshot.csv`) so the exercise runs deterministically with no network access. If you connect the live index via `/as:connect-mcp` (`mcp.normaindex.com`), always verify any live updates against dated cut sheets before issuing specs.

## Paired Arch Studio Workflows

- [`/as:product-audit`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/product-audit) - verify SKU evidence, discrepancies, and unknown compliance fields.
- [`/as:product-match`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/product-match) - flag near-match alternates (`LH-CH-409` vs. `LH-CH-402`) that look similar but are not approved.
- [`/as:master-schedule`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/master-schedule) - protect baseline schedules until discrepancies are resolved.
- [`/as:ffe-spec-book`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/ffe-spec-book) / [`/as:product-enrich`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/product-enrich) - assemble verified entries after cleanup.
- [`/as:connect-mcp`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/connect-mcp) - optional live connection to `mcp.normaindex.com`.

## What Is Inside `sandbox/`

- `ffe_schedule_14F.csv` - 12 FF&E line items (`FFE-01` through `FFE-12`) with planted traps.
- `lever_house_ffe_standards_v3.md` - approved SKUs, finishes, seat heights, acoustic minimums, and CAL 133 rules.
- `norma_index_snapshot.csv` - offline mirror of a read-only Norma product index lookup containing active, discontinued, and near-match products.

Do **not** read `ANSWER-KEY.md` until your agent completes its run.

## Work-Plan-First Protocol

1. Load approved SKU rules from `lever_house_ffe_standards_v3.md` and product status from `norma_index_snapshot.csv`.
2. For every line item in `ffe_schedule_14F.csv`, check: status (`active` vs. `discontinued`), standards approval (watch for near-match SKUs), seat-height dimension, finish code, `STC` / `NRC` minimums, `CAL 133` fire-rating evidence, and line-total arithmetic (`qty * unit_cost_usd`).
3. Keep silent compliance fields (`UNKNOWN` / `MISSING`) explicitly flagged as open submittals.

## Exact Prompts

```text
Audit sandbox/ffe_schedule_14F.csv against sandbox/lever_house_ffe_standards_v3.md and sandbox/norma_index_snapshot.csv.
Give me a short check plan first, then return:
1. An exception table covering every discontinued SKU, unapproved near-match SKU, dimension mismatch, finish mismatch, acoustic shortfall (STC/NRC), missing CAL 133 proof, and line-total math error.
2. Separate "Confirmed Clean" items from "Blocked / Open Submittal" items.
3. Show both the stated schedule total and the arithmetic-corrected total. Do not fabricate CAL 133 compliance where the index says UNKNOWN.
```

## Run the Deterministic Verifier

Run from inside this demo folder (`02-aec-workflows/03-ffe-schedule-check/`):

```bash
python3 scripts/verify_ffe.py --sandbox sandbox
```

The verifier validates required CSV headers, non-empty data rows, and `math.isfinite()` on numeric columns, and exits `1` on the untouched `sandbox/` with findings matching `ANSWER-KEY.md` 1-to-1.

## Pass Criteria

- Flags all 8 planted discrepancies (`FFE-DISC-01`, `FFE-NEAR-01`, `FFE-DIM-01`, `FFE-FIN-01`, `FFE-STC-01`, `FFE-FIRE-01`, `FFE-MATH-01`, `FFE-NRC-01`).
- Confirms the 4 clean control items (`FFE-05`, `FFE-09`, `FFE-10`, `FFE-12`).
- Reports stated total `$104,900.00` vs. arithmetic-corrected total `$105,800.00` (`+$900.00` on `FFE-08`).
- Preserves `LH-LG-150` `CAL 133` status as `UNKNOWN / MISSING` rather than asserting compliance.
