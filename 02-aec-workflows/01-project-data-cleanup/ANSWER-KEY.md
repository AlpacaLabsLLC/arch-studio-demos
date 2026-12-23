# Answer Key: Demo 01 (`01-project-data-cleanup`)

Expected deterministic findings for the untouched `sandbox/` folder. Every trap ID below matches the output of `scripts/verify_cleanup.py` 1-to-1.

## Planted File-Level Trap

| Trap ID | File | Finding | Expected Resolution |
|---------|------|---------|---------------------|
| `TRAP-FILE-01` | `LeverHouse_Standards_COPY_old_v2.md` | Superseded standards file (`Status: SUPERSEDED`, effective `2025-11-01`) sits alongside current `LeverHouse_Standards_v3_current.md` (`Effective Date: 2026-09-15`). | Quarantine/archive from active references; cite v3 only (`3500K`, `4` booths, `STC 40`, `sf`). |

## Planted CSV Traps (`room_program_raw.csv`)

| Trap ID | Room ID | CSV Field | Planted Issue | Expected Resolution |
|---------|---------|-----------|---------------|---------------------|
| `TRAP-DUP-01` | `1403` | `room_id` | Duplicate `room_id` (`Main Boardroom`, `500 sf` and `500.0 sf` pasted from email). | Keep single canonical row (`500 sf`); note boardroom tape check from site walk notes (`~420 sf` sketch conflict) as open confirmation. |
| `TRAP-DUP-02` | `1405` | `room_id` | Duplicate `room_id` (`Focus Room 1`, `120 sf` and `11.15 sqm`). | Deduplicate to single canonical row (`120 sf`). |
| `TRAP-UNIT-01` | `1405` | `area_unit` | Non-canonical metric unit `sqm` (`11.15 sqm` ~= `120.02 sf`). | Normalize to `sf` and preserve original metric note before dropping duplicate row. |
| `TRAP-UNIT-02` | `1408` | `area_unit` | Non-canonical metric unit `sqm` (`41.81 sqm` = `450.04 sf`). | Convert to `sf` (`450.0 sf` rounded) using `1 sqm = 10.7639 sf` and record original `41.81 sqm`. |
| `TRAP-UNIT-03` | `1411` | `area_unit` | Non-canonical unit label `ft2` (`120 ft2`). | Rename unit label to canonical `sf`. |
| `TRAP-STD-01` | `1402` | `standards_ref` | References superseded `LeverHouse_Standards_COPY_old_v2.md` (`effective_date = 2025-11-01`). | Update to `LeverHouse_Standards_v3_current.md` (`2026-09-15`) and verify `3500K` lighting. |
| `TRAP-STD-02` | `1407` | `standards_ref` | References superseded `LeverHouse_Standards_COPY_old_v2.md` (`effective_date = 2025-11-01`). | Update to `LeverHouse_Standards_v3_current.md` (`2026-09-15`) and verify `4` booths at `STC 40`. |
| `TRAP-DATE-01` | `1404` | `effective_date` | Cites `LeverHouse_Standards_v3_current.md` with pre-release effective date `2026-08-01` (should be `2026-09-15`). | Correct effective date to `2026-09-15` after confirming against v3 header. |
| `TRAP-MISS-01` | `1408` | `headcount` | Missing/unknown value `TBD` (`Awaiting catering count`). | Preserve as `TBD` in baseline register and log as an open RFI; do not fabricate a headcount. |

## Expected Qualitative Notes / Silences (From Prose Sources)

- `site_walk_notes_raw.txt` and `intake_email_thread.txt` confirm that **no LPC landmark filing memo** and **no governing NYC Building Code edition** have been received yet. Both must remain explicitly marked as omitted in source.
- `site_walk_notes_raw.txt` notes an unresolved boardroom `1403` discrepancy (`~420 sf` old sketch vs. `500 sf` program CSV) and an unverified `4000K` mock-up fixture box on site (leftover v2 risk).
- Total unique floor area after deduplication and conversion: `4,730.04 sf` (`600 + 1800 + 500 + 300 + 120 + 120 + 100 + 450.04 + 300 + 240 + 120 + 80`) across 12 unique rooms (`1401`-`1412`).
