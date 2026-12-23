# Demo 02: Drawing Set Check and Markup (Lever House 14th Floor)

Run a cross-sheet coordination audit across three drawing sheet excerpts (`A-101`, `A-102`, `A-201`), a combined door/room schedule CSV, and a schematic SVG floor plan. Output both a structured redline/RFI log **and** an annotated SVG or HTML markup overlay.

## Paired Arch Studio Workflows

- [`/as:drawing-quantity-extract`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/drawing-quantity-extract) - extract door tags, booth counts, and room callouts from sheets.
- [`/as:schedule-quantity-reconcile`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/schedule-quantity-reconcile) - reconcile schedule rows against plan callouts without guessing.
- [`/as:rfi-submittal`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/rfi-submittal) - turn cross-sheet conflicts and omitted code/landmark facts into structured RFIs.
- [`/as:lighting-report-extract`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/lighting-report-extract) - verify RCP luminaire color temperature and exit-sign callouts.
- [`/as:nyc-landmarks`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/nyc-landmarks) - follow-up due diligence when LPC filing status is missing on a landmark building (Lever House).

## What Is Inside `sandbox/`

- `sheet_A101_floor_plan_revB.txt` - overall floor plan keynotes, room dimensions, booth count, and door tags (`Rev B`, `2026-10-08`).
- `sheet_A102_enlarged_core_revA.txt` - enlarged core and boardroom callouts (`Rev A`, `2026-09-20`, stale revision).
- `sheet_A201_rcp_lighting_revB.txt` - reflected ceiling and lighting plan callouts (`Rev B`, `2026-10-08`).
- `door_and_room_schedule.csv` - combined room, door, enlarged-plan, and RCP schedule extract with planted errors.
- `plan_A101_schematic.svg` - clean, valid schematic SVG floor plan for visual inspection and redline markup output.

Do **not** read `ANSWER-KEY.md` until your agent completes its run.

## Work-Plan-First Protocol

1. Compare revision IDs and issue dates across `A-101`, `A-102`, `A-201`, and `door_and_room_schedule.csv`.
2. Verify every door tag shown on `A-101` (`sheet_A101_floor_plan_revB.txt` and `plan_A101_schematic.svg`) exists in `door_and_room_schedule.csv`.
3. Check schedule math (`length_ft * width_ft == scheduled_area_sf`), duplicate rooms, clearance minimums (`>= 36 in`), ADA turning-circle callouts, phone booth counts, lighting CCT (`3500K`), and exit-sign tags.
4. Check for silences: verify whether the sheets state the governing **NYC Building Code edition** or **LPC landmark filing status**.
5. Output a redline/RFI log plus an annotated copy of `plan_A101_schematic.svg` (or self-contained HTML redline sheet) highlighting conflicts visually.

## Exact Prompts

### Prompt 1: Cross-Sheet Audit and Redline/RFI Log

```text
Audit every file in sandbox/ for the Lever House 14th Floor drawing set.
Present a short plan first, then produce a structured redline/RFI log table with ID, sheet/file, room/tag, conflict description, severity, and recommended action.
Explicitly check:
1. Sheet revision and date alignment (A-101, A-102, A-201).
2. Door tag coverage between sheet_A101_floor_plan_revB.txt, plan_A101_schematic.svg, and door_and_room_schedule.csv.
3. Room area math (length_ft * width_ft), duplicate room rows, clear width pinches (< 36 in), booth counts, ADA turning circles, lighting CCT (3500K baseline), and exit-sign tags.
4. Silence check: note any missing governing NYC code edition or LPC landmark filing status. Do not guess or invent code years or filing numbers.
```

### Prompt 2: Annotated Markup Overlay

```text
Using sandbox/plan_A101_schematic.svg as the base underlay, write a new file markup_A101_redline.svg (or markup_A101_redline.html) that overlays numbered redline clouds and callout bubbles matching each RFI in your log. Do not modify any original file in sandbox/.
```

## Run the Deterministic Verifier

Run from inside this demo folder (`02-aec-workflows/02-drawing-set-check-and-markup/`):

```bash
python3 scripts/verify_drawings.py --sandbox sandbox
```

The verifier validates required CSV headers, non-empty data rows, and `math.isfinite()` on numeric schedule values. It exits `1` on the untouched `sandbox/` with findings matching `ANSWER-KEY.md` 1-to-1.

## Pass Criteria

- Catches all 10 planted schedule/sheet discrepancies (`DRW-REV-01`, `DRW-AREA-01`, `DRW-MATH-01`, `DRW-DUP-01`, `DRW-TAG-01`, `DRW-CLR-01`, `DRW-ADA-01`, `DRW-BTH-01`, `DRW-CCT-01`, `DRW-EXIT-01`).
- Flags both intentional silences (`SILENCE-01`: NYC Building Code edition omitted; `SILENCE-02`: LPC landmark filing status omitted) without inventing dates or docket numbers.
- Produces a valid annotated markup file (SVG parses as XML, or HTML renders cleanly) referencing the actual redline IDs without overwriting `sandbox/plan_A101_schematic.svg`.
