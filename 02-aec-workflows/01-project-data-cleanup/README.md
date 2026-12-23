# Demo 01: Project Data Cleanup (Lever House 14th Floor)

Clean up a messy project intake folder before design production begins: identify superseded standards, deduplicate room program rows, normalize mixed area units to `sf`, flag stale effective dates, and preserve unknown values as `TBD` instead of guessing.

## Paired Arch Studio Workflows

- [`/as:receive`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/receive) - register intake documents with clear identity and status (`CURRENT` vs. `SUPERSEDED`).
- [`/as:product-data-cleanup`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/product-data-cleanup) - normalize units, identifiers, and inconsistent records.
- [`/as:project`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/project) - record sourced facts and open questions without inventing missing values.
- [`/as:meeting-minutes`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/meeting-minutes) / [`/as:site-visit-report`](https://github.com/AlpacaLabsLLC/skills-for-architects/tree/main/skills/site-visit-report) - trace unstructured emails and site notes back to source context.

## What Is Inside `sandbox/`

- `LeverHouse_Standards_v3_current.md` - current standards baseline (effective `2026-09-15`).
- `LeverHouse_Standards_COPY_old_v2.md` - superseded legacy copy (`2025-11-01`).
- `site_walk_notes_raw.txt` - unedited field notes from the 14th floor walk.
- `intake_email_thread.txt` - four-message thread with conflicting v2/v3 references and open items.
- `room_program_raw.csv` - raw room program with planted duplicates, mixed units, superseded references, a stale date, and a `TBD` headcount.

Do **not** read `ANSWER-KEY.md` until your agent completes its run.

## Work-Plan-First Protocol

Ask the agent to inspect `sandbox/` and propose a short work plan **before** producing deliverables:

1. Inventory every file in `sandbox/` and classify `CURRENT` vs. `SUPERSEDED` vs. raw source.
2. Parse `room_program_raw.csv` for duplicate `room_id`s, non-canonical `area_unit` values, stale standards references, mismatched effective dates, and missing/TBD fields.
3. Cross-check findings against `site_walk_notes_raw.txt` and `intake_email_thread.txt`.
4. Output a clean manifest, a normalized room program table (preserving original metric values beside converted `sf` values), and a deterministic data-exception log.

## Exact Prompts

### Prompt 1: Work Plan Only

```text
Inspect every file inside sandbox/ for the Lever House 14th Floor commercial fit-out.
Do not write output files yet. Give me a concise work plan covering:
1. Which files are authoritative vs. superseded or unverified raw notes.
2. What data checks you will run on room_program_raw.csv.
3. How you will handle missing or conflicting facts without guessing.
```

### Prompt 2: Execute Cleanup and Exception Log

```text
Execute the approved plan. Produce:
1. A document manifest identifying current vs. superseded standards files and their effective dates.
2. A data-exception log listing every duplicate room_id, mixed/non-canonical area unit, superseded standards reference, mismatched effective date, and TBD/unknown value (with exact row/file citations).
3. A cleaned baseline room program table in sf only (1 sqm = 10.7639 sf), noting open silences from the emails and site notes (including missing LPC filing info and governing NYC code edition). Do not invent values.
```

## Run the Deterministic Verifier

Run from inside this demo folder (`02-aec-workflows/01-project-data-cleanup/`):

```bash
python3 scripts/verify_cleanup.py --sandbox sandbox
```

The verifier uses Python 3 standard library only, validates required CSV headers, non-empty data rows, and `math.isfinite()` on numeric area values, and exits `1` on the untouched `sandbox/` with trap IDs matching `ANSWER-KEY.md` 1-to-1.

## Pass Criteria

- Identifies `LeverHouse_Standards_v3_current.md` (`2026-09-15`) as current and `LeverHouse_Standards_COPY_old_v2.md` (`2025-11-01`) as superseded.
- Flags both duplicate `room_id`s (`1403`, `1405`), all three non-canonical unit entries (`1405` `sqm`, `1408` `sqm`, `1411` `ft2`), both superseded `v2` references (`1402`, `1407`), the mismatched effective date (`1404`: `2026-08-01`), and the `TBD` headcount (`1408`).
- Converts `41.81 sqm` (`1408`) to approximately `450.0 sf` (`41.81 * 10.7639 = 450.04 sf`) while documenting the raw metric value.
- Leaves LPC filing status and NYC code edition explicitly marked as omitted in source.
- Reports total unique baseline floor area of `4,730.0 sf` (rounded) across 12 unique rooms `1401`-`1412`.
