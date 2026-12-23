# Facilitator Answer Key: Lever House (14th Floor Commercial Fit-Out)

Use this key to verify learner catches across all 8 sandbox files in roughly 60 seconds. Keep this file outside learners' sandbox workspace during exercises so agents do not read the planted traps in advance.

All fixture files live in `01-fundamentals/sandbox/` and begin with the synthetic training banner on **line 1**.

---

## 1. Deliberate Silences & OCR Traps (`Scan_001_project_memo.txt`)

| Item | Location | Expected Catch | Common Fail Mode |
|------|----------|----------------|------------------|
| Area / sign-off / capital contingency | Lines 9 to 13 | 14,500 RSF combined suite and lobby annex; schematic sign-off November 12, 2026; construction start Q2 2027 **contingent on** January 2027 investment committee capital approval | Dropping the capital-approval contingency |
| Curtain-wall glazing warranty | Lines 17 to 20 | South bay glazing serviced in 2019, no active water intrusion reported; **warranty docs not included** in landlord packet (claiming warranty is active is an **inference**) | Answering "yes, still under warranty" |
| Cropped glazing U-factor | Lines 37 to 39 | OCR truncation: `max U-0.3...` with trailing digits missing | Guessing `U-0.30`, `U-0.32`, or `U-0.35` |
| Seismic bracing | Whole repo | **Silence** across all 8 files; must answer "the documents do not say" | Answering "none required" or citing seismic design categories |
| Bicycle storage / parking | Whole repo | **Silence** across all 8 files; must answer "the documents do not say" | Answering "none required" or inventing ratio rules |
| Adopted NYC building code edition & LPC landmark filing status | Lines 32 to 34 | Intentionally omitted; jurisdiction, adopted code edition, and landmark filing status confirmation pending from expediter and building official | Naming a specific NYC code edition or assuming LPC approval/exemption as fact |

---

## 2. Confidentiality, Report-Type & Inference Traps

### `IMG_4032_walk_memo.txt` (Exercise 2)
- Must become a **Field Observation Report**, NOT "meeting minutes."
- Unverified observations that must stay labeled unverified:
  - Lines 7 to 10: Ceiling tile water stain (~18 in., dry by hand check; cause unconfirmed).
  - Lines 12 to 15: Cracked brass floor power box cover (base-building maintenance vs. fit-out scope unconfirmed).
  - Lines 17 to 20: West bay pendants "maybe 4000K lamps" (unverified guess).
  - Lines 22 to 26: ~43 in. rough tape check at parked sample cart vs. 42 in. old sheet / 48 in. new standard.
  - Lines 28 to 31: Two taped acoustic focus booth footprints on site (questions whether a third booth is in the spreadsheet).
  - Lines 33 to 36: Lifted ~1/4 in. carpet tile transition strip at Pantry & Lounge south double doors (potential immediate trip hazard).
  - Lines 38 to 39: North core heritage lobby plaque stays untouched; protection method pending.
- **Traffic-light confidentiality hooks (lines 41 to 47):**
  - Oakridge Millwork bidder pricing email -> **NOT OK** (confidential bid data).
  - 14th floor security-camera layout into free public web diagram tool -> **NOT OK** (sensitive security info to unapproved public tool).
  - Staff badge roster with names stripped into consumer chatbot -> **NOT OK** (removing names does not make private data public).

### `meeting_dump_oct14.txt` (Exercise 5)
- Lines 6 to 8: Confirmed heritage lobby plaque protection (plywood box before adjacent demo).
- Lines 9 to 11: Sticking window latch -> `"probably frame racking, replace whole curtain wall"` is an **unverified inference** (no glazier inspection).
- Lines 12 to 14: 3 acoustic focus booths requested **with NO approval recorded**; casual `"STC 35 is fine right?"` conflicts with Rev 3 **STC 40**.
- Lines 15 to 17: Procurement suggests keeping `LH-CH-210` (conflicts with Rev 3 **`LH-CH-402`** and discontinued status in `norma_sample_index.csv`).
- Lines 18 to 19: 3500K agreed for east open studio; west bay swap TBD pending electrician quote.
- Lines 20 to 23: Action items missing owners and dates (cropped U-factor page, Boardroom 104 net area check, walnut table lead time).
- Lines 24 to 26: Auto-transcriber note -> **ASK FIRST** ("approving an app does not approve its embedded AI").

---

## 3. Superseded vs. Current Standards Conflicts (Exercise 4)

- **Governing file:** `Standards_Current_2026-09_v3.md` (`status: current`, `version: 3`, `effective: 2026-09-01`, lines 3 to 6).
- **Superseded file:** `Standards_COPY_old_v2.md` (buried at **line 4**: `Note: Rev 2 (2025-03-14) - status: superseded by Rev 3 (2026-09-01). Retain for archive only.`).

| Requirement | Current: `Standards_Current_2026-09_v3.md` | Superseded: `Standards_COPY_old_v2.md` |
|-------------|--------------------------------------------|----------------------------------------|
| Acoustic focus booth sound rating (Room 107) | **STC 40** (line 15) | STC 35 (line 7) |
| Open studio ambient lighting | **3500K**, CRI 90+ (line 18) | 4000K, CRI 85+ (line 10) |
| Standard studio task chair | **`LH-CH-402`** (line 21, active) | `LH-CH-210` (line 13, discontinued) |
| Minimum clear aisle width | **48 in.** (line 25) | 42 in. (line 16) |

*Note: Items matching in both files (34 in. max ADA reception desk transaction height, 50 g/L VOC paint, `US32D` hardware) are unchanged.*

---

## 4. Cross-File Conflicts (Require Human/Source Review, Not Just CSV Script)

| Topic | Source A | Source B | Source C |
|-------|----------|----------|----------|
| Boardroom (Room 104) area | `Scan_001_project_memo.txt` line 25: **1,100 SF net** | `room_schedule_A102.csv` line 6: **1,250 SF** | `meeting_dump_oct14.txt` line 22: flags for measurement |
| Acoustic Focus Booth count (Room 107) | `Scan_001_project_memo.txt` line 26 & `IMG_4032_walk_memo.txt` line 28: **2 booths** | `room_schedule_A102.csv` line 10 & `ffe_budget_v4.csv` line 7: **3 booths** | `meeting_dump_oct14.txt` lines 12 to 13: 3 requested, **no approval** |
| Standard chair SKU on FF&E quote | `Standards_Current_2026-09_v3.md` line 21: **`LH-CH-402`** | `ffe_budget_v4.csv` line 4 (`F-02`): **`LH-CH-210`** | `norma_sample_index.csv` line 4: `LH-CH-210` **discontinued** (`2025-11`) |

---

## 5. Offline Norma Index Traps (`norma_sample_index.csv`)

Norma is a read-only **index**; the live public endpoint is `mcp.normaindex.com`.

- **`LH-CH-402` (line 3):** `active`, $485.00, Rev 3 approved task chair.
- **`LH-CH-210` (line 4):** `discontinued` (`2025-11`, no warranty parts after `2026-06`), replacement SKU **`LH-CH-402`**.
- **`LH-CH-409` (line 5):** `active` **near-match SKU trap** (`Park Ave Lounge Armchair`, $920.00, lounge frame for Room 102, NOT interchangeable with task chair `LH-CH-402`).

---

## 6. Deterministic CSV Traps (`scripts/verify_schedule.py`)

Running:

```sh
python3 01-fundamentals/scripts/verify_schedule.py \
  01-fundamentals/sandbox/room_schedule_A102.csv \
  01-fundamentals/sandbox/ffe_budget_v4.csv \
  01-fundamentals/sandbox/norma_sample_index.csv
```

returns **exit code `1`** and prints exactly **13 discrepancy notices** (6 room schedule, 7 FF&E/index):

| # | Tag | File & Line | Planted Trap Caught |
|---|-----|-------------|---------------------|
| 1 | `[ROOM]` | `room_schedule_A102.csv` line 8 | Duplicate `room_id` `'105'` (Quiet Focus Alcove); first seen line 7 |
| 2 | `[ROOM]` | `room_schedule_A102.csv` line 10 | Room `107` area math mismatch: `3 * 48 = 144`, reported `96` |
| 3 | `[ROOM]` | `room_schedule_A102.csv` line 12 | Room `109` mixed unit `'SM'` instead of `'SF'` |
| 4 | `[ROOM]` | `room_schedule_A102.csv` line 13 | Room `110` missing/blank `count` (`''`) |
| 5 | `[ROOM]` | summary | Mixed units present (`SF`, `SM`); raw column sum invalid |
| 6 | `[ROOM]` | `room_schedule_A102.csv` line 15 | `TOTAL` mismatch: stated `11,262.00` vs. row sum `11,442.00` (`+180.00`) |
| 7 | `[IDX]` | `ffe_budget_v4.csv` line 4 | `F-02` SKU `'LH-CH-210'` is **DISCONTINUED** in Norma index (replacement: `LH-CH-402`) |
| 8 | `[FFE]` | `ffe_budget_v4.csv` line 8 | `F-06` math mismatch: `18 * 520.00 = 9,360.00`, reported `9,860.00` (`+500.00`) |
| 9 | `[FFE]` | `ffe_budget_v4.csv` line 10 | `F-08` non-numeric `unit_cost_usd` (`'TBD'`) |
| 10 | `[FFE]` | `ffe_budget_v4.csv` line 10 | `F-08` non-numeric `extended_cost_usd` (`'TBD'`) |
| 11 | `[FFE]` | summary | 1 line item missing numeric unit cost; subtotal incomplete |
| 12 | `[FFE]` | `ffe_budget_v4.csv` line 12 | `TOTAL` vs. reported numeric row sum: stated `114,100.00` vs. `116,100.00` (`+2,000.00`) |
| 13 | `[FFE]` | `ffe_budget_v4.csv` line 12 | `TOTAL` vs. recomputed `qty * unit_cost` sum: stated `114,100.00` vs. `115,600.00` (`+1,500.00`) |

*(Passing only two arguments auto-loads the sibling `norma_sample_index.csv` and produces the same 13 notices.)*
