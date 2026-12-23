# Answer Key: Demo 03 (`03-ffe-schedule-check`)

Expected deterministic findings for the untouched `sandbox/` folder. Every finding ID below matches `scripts/verify_ffe.py` 1-to-1.

## Planted FF&E and Index Discrepancies

| Finding ID | Item ID | SKU | Planted Issue | Expected Resolution |
|------------|---------|-----|---------------|---------------------|
| `FFE-DIM-01` | `FFE-01` | `LH-CH-402` | Seat-height mismatch: schedule lists `20.0 in`, Standards v3 and Norma index list `18.0 in`. | Confirm ergonomic spec and correct schedule to `18.0 in`. |
| `FFE-DISC-01` | `FFE-02` | `LH-CH-210` | Discontinued SKU: `LH-CH-210` was discontinued `2026-04-01` in Norma index and is not approved in Standards v3. | Replace with approved `LH-CH-402` (confirm qty and pricing). |
| `FFE-NEAR-01` | `FFE-03` | `LH-CH-409` | Unapproved near-match SKU: `LH-CH-409` is `active` in Norma index, but NOT on Lever House v3 approved list (seat height `19.5 in` vs. `18.0 in`). | Reject substitution or obtain written variance approval before ordering. |
| `FFE-FIN-01` | `FFE-04` | `LH-TB-110` | Finish code mismatch: schedule lists `FN-MAP-01`, approved finish in Standards v3 is `FN-WAL-03`. | Update finish code to `FN-WAL-03` or issue finish variance. |
| `FFE-STC-01` | `FFE-06` | `LH-PB-301` | Acoustic shortfall: schedule lists `STC 35`, Standards v3 and Norma index require `STC 40` minimum. | Confirm `STC 40` certified booth assembly in submittal. |
| `FFE-FIRE-01` | `FFE-07` | `LH-LG-150` | Missing `CAL 133` fire-rating proof on public lounge seating: schedule says `MISSING` and Norma index reports `UNKNOWN` (source silence). | Hold PO pending certified `CAL 133` test report from manufacturer; do not guess compliance. |
| `FFE-MATH-01` | `FFE-08` | `LH-DK-200` | Bad row arithmetic: `18 * $950.00 = $17,100.00`, schedule states `$16,200.00` (`-$900.00` understatement). | Correct line total to `$17,100.00`. |
| `FFE-NRC-01` | `FFE-11` | `LH-AC-112` | Acoustic shortfall: schedule lists `NRC 0.70`, Standards v3 and Norma index require `NRC 0.85` minimum. | Upgrade panel spec to `NRC 0.85` rating. |

## Clean Control Items (Pass All Checks)

- `FFE-05` (`LH-LT-205`, room `1402`, qty `16`, `$7,600.00`)
- `FFE-09` (`LH-ST-080`, room `1403`, qty `2`, `$4,200.00`)
- `FFE-10` (`LH-ST-090`, room `1401`, qty `2`, `$1,760.00`)
- `FFE-12` (`LH-CR-050`, room `1408`, qty `10`, `$4,100.00`)

## Schedule Totals

- Stated schedule total: `$104,900.00`
- Arithmetic-corrected total: `$105,800.00` (variance: `+$900.00` on `FFE-08`)
