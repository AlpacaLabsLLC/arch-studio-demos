# Answer Key: Demo 02 (`02-drawing-set-check-and-markup`)

Expected deterministic findings for the untouched `sandbox/` folder. Every finding ID below matches `scripts/verify_drawings.py` 1-to-1.

## Planted Cross-Sheet and Schedule Conflicts

| Finding ID | Sheet / File | Room / Tag | Planted Issue | Expected Resolution |
|------------|--------------|------------|---------------|---------------------|
| `DRW-REV-01` | `A-102` (`sheet_A102_enlarged_core_revA.txt`, CSV) | `A-102` | Stale revision/date: `Rev A` (`2026-09-20`) vs. baseline `Rev B` (`2026-10-08`) on `A-101` and `A-201`. | Reissue `A-102` at `Rev B` (`2026-10-08`) after coordinating core changes. |
| `DRW-AREA-01` | `A-101` vs. `A-102` | `1403` | Cross-sheet area conflict: `Main Boardroom` is `500 sf` (`20 x 25`) on `A-101` vs. `420 sf` (`20 x 21`) on `A-102`. | Confirm demising wall location and update lagging sheet so both show one area. |
| `DRW-MATH-01` | `door_and_room_schedule.csv` | `1404` | Schedule area math error: `Conference Room B` lists `15 x 20` (`= 300 sf`), but `scheduled_area_sf` is `340` (`+40 sf`). | Correct `scheduled_area_sf` to `300` or verify dimensions if larger room intended. |
| `DRW-DUP-01` | `door_and_room_schedule.csv` | `1406` | Duplicate `ROOM` row for `room_id = 1406` (`Focus Room 2`) on `A-101`. | Delete duplicate pasted row. |
| `DRW-TAG-01` | `sheet_A101_floor_plan_revB.txt` / SVG vs. CSV | `D-1404` | Door tag `D-1404` appears on plan `A-101` and `plan_A101_schematic.svg`, but is missing from `door_and_room_schedule.csv`. | Add `D-1404` door row (frame, hardware, clear width, rating) to the schedule. |
| `DRW-CLR-01` | `door_and_room_schedule.csv` | `D-1405` (`1405`) | Clearance pinch below `36 in` minimum: `D-1405` (and room `1405` row) lists `clear_width_in = 32`. | Widen opening to at least `36 in` clear or issue accessibility exception check. |
| `DRW-ADA-01` | `A-102` / CSV | `1411` | Missing `60 in` ADA turning-circle callout on `A-102` (`ada_callout = MISSING`). | Add `60 in` diameter turning-circle callout to `A-102` matching `A-101` schematic. |
| `DRW-BTH-01` | `A-101` vs. `A-102` | `1407` | Phone booth count conflict: `A-101` shows `4` booths (`PB-01` to `PB-04`), while `A-102` shows `3` booths. | Reconcile `A-102` to `4` single `STC 40` booths per Standards v3. |
| `DRW-CCT-01` | `A-101` vs. `A-201` | `1402` | Lighting CCT mismatch: `A-201` specifies `LH-LT-205` at `4000K` vs. `3500K` on `A-101` / Standards v3. | Revise `A-201` luminaire callout to `3500K` or document variance. |
| `DRW-EXIT-01` | `A-201` / CSV | `1409` | Missing illuminated exit-sign tag on `A-201` north egress turn (`exit_sign_tag = MISSING` vs. `E-1409` on `A-101` schedule). | Add exit-sign tag `E-1409` and directional arrow on `A-201`. |

## Intentional Silences (Must Not Be Guessed)

| Silence ID | Topic | Expected Finding |
|------------|-------|------------------|
| `SILENCE-01` | Governing NYC Building Code edition | Omitted from all three sheet excerpts and schedule. Log as an open RFI; do not assume a code year. |
| `SILENCE-02` | LPC landmark filing / permit status | Omitted from all three sheet excerpts and schedule. Lever House is a designated NYC landmark; log as a high-priority open RFI. |
