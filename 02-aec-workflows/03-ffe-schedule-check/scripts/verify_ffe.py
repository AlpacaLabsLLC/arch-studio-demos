#!/usr/bin/env python3
"""Deterministic verifier for Demo 03: FF&E Schedule Check (Lever House 14F).

Stdlib-only. Checks:
- Required CSV headers, non-empty data rows, and finite numeric values (exit 2).
- Cross-checks ffe_schedule_14F.csv against norma_index_snapshot.csv and
  Lever House v3 approved SKU standards rules (discontinued, unapproved near-match,
  seat height mismatch, finish mismatch, STC/NRC shortfalls, missing CAL 133 proof,
  and row arithmetic). Exits 1 on planted traps, 0 when clean.
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path

SCHEDULE_HEADERS = [
    "item_id",
    "room_id",
    "sku",
    "product_name",
    "qty",
    "unit_cost_usd",
    "line_total_usd",
    "seat_height_in",
    "finish_code",
    "acoustic_stc",
    "nrc_rating",
    "cal133_proof",
    "source_note",
]

INDEX_HEADERS = [
    "sku",
    "manufacturer",
    "product_name",
    "category",
    "status",
    "discontinued_date",
    "seat_height_in",
    "acoustic_stc",
    "nrc_rating",
    "cal133_status",
    "default_finish",
    "index_source",
    "verified_date",
]

CAL133_VERIFIED_VALUES = {"PASS", "PASSED", "VERIFIED", "CERTIFIED", "COMPLIANT"}

APPROVED_STANDARDS = {
    "LH-CH-402": {"finish": "FN-BLK-MESH", "seat_height_in": 18.0, "min_stc": 0, "min_nrc": 0.0, "cal133_required": False},
    "LH-TB-110": {"finish": "FN-WAL-03", "seat_height_in": 0.0, "min_stc": 0, "min_nrc": 0.0, "cal133_required": False},
    "LH-LT-205": {"finish": "FN-ALU-MAT", "seat_height_in": 0.0, "min_stc": 0, "min_nrc": 0.0, "cal133_required": False},
    "LH-PB-301": {"finish": "FN-OAK-FLT", "seat_height_in": 0.0, "min_stc": 40, "min_nrc": 0.0, "cal133_required": False},
    "LH-LG-150": {"finish": "FN-GRY-TWL", "seat_height_in": 17.5, "min_stc": 0, "min_nrc": 0.0, "cal133_required": True},
    "LH-DK-200": {"finish": "FN-OAK-MAT", "seat_height_in": 0.0, "min_stc": 0, "min_nrc": 0.0, "cal133_required": False},
    "LH-ST-080": {"finish": "FN-WAL-03", "seat_height_in": 0.0, "min_stc": 0, "min_nrc": 0.0, "cal133_required": False},
    "LH-ST-090": {"finish": "FN-TRZ-WHT", "seat_height_in": 0.0, "min_stc": 0, "min_nrc": 0.0, "cal133_required": False},
    "LH-AC-112": {"finish": "FN-FELT-CHR", "seat_height_in": 0.0, "min_stc": 0, "min_nrc": 0.85, "cal133_required": False},
    "LH-CR-050": {"finish": "FN-BLK-STL", "seat_height_in": 30.0, "min_stc": 0, "min_nrc": 0.0, "cal133_required": False},
}


def read_csv_rows(csv_path: Path, required_headers: list[str]) -> list[dict[str, str]]:
    if not csv_path.is_file():
        print(f"INPUT ERROR: CSV not found: {csv_path}", file=sys.stderr)
        sys.exit(2)

    raw_lines = csv_path.read_text(encoding="utf-8").splitlines()
    data_lines = [line for line in raw_lines if line.strip() and not line.lstrip().startswith("[SYNTHETIC TRAINING FIXTURE:")]
    if not data_lines:
        print(f"INPUT ERROR: CSV has no header or data: {csv_path}", file=sys.stderr)
        sys.exit(2)

    reader = csv.DictReader(data_lines)
    if reader.fieldnames is None:
        print(f"INPUT ERROR: Missing CSV header row: {csv_path}", file=sys.stderr)
        sys.exit(2)

    actual_headers = [h.strip() for h in reader.fieldnames]
    missing = [h for h in required_headers if h not in actual_headers]
    if missing:
        print(f"INPUT ERROR: Missing required CSV headers {missing} in {csv_path}", file=sys.stderr)
        sys.exit(2)

    rows = [row for row in reader if any((v or "").strip() for v in row.values())]
    if not rows:
        print(f"INPUT ERROR: CSV contains header only (0 data rows): {csv_path}", file=sys.stderr)
        sys.exit(2)
    return rows


def parse_finite_float(raw: str, label: str) -> float:
    try:
        value = float(raw.strip())
    except (ValueError, AttributeError):
        print(f"INPUT ERROR: Non-numeric {label}: {raw!r}", file=sys.stderr)
        sys.exit(2)
    if not math.isfinite(value):
        print(f"INPUT ERROR: Non-finite {label}: {raw!r}", file=sys.stderr)
        sys.exit(2)
    return value


def main() -> int:
    default_sandbox = Path(__file__).resolve().parent.parent / "sandbox"
    parser = argparse.ArgumentParser(description="Verify Lever House 14F FF&E schedule against standards and Norma index snapshot.")
    parser.add_argument("--sandbox", type=Path, default=default_sandbox, help="Path to sandbox folder")
    parser.add_argument("--schedule", type=Path, default=None, help="Override path to ffe_schedule_14F.csv")
    parser.add_argument("--index", type=Path, default=None, help="Override path to norma_index_snapshot.csv")
    args = parser.parse_args()

    sandbox = args.sandbox
    schedule_path = args.schedule if args.schedule is not None else sandbox / "ffe_schedule_14F.csv"
    index_path = args.index if args.index is not None else sandbox / "norma_index_snapshot.csv"

    schedule_rows = read_csv_rows(schedule_path, SCHEDULE_HEADERS)
    index_rows = read_csv_rows(index_path, INDEX_HEADERS)

    index_by_sku: dict[str, dict[str, str]] = {}
    for idx, row in enumerate(index_rows, start=1):
        sku = row["sku"].strip()
        parse_finite_float(row["seat_height_in"], f"index seat_height_in (row {idx}, {sku})")
        parse_finite_float(row["acoustic_stc"], f"index acoustic_stc (row {idx}, {sku})")
        parse_finite_float(row["nrc_rating"], f"index nrc_rating (row {idx}, {sku})")
        index_by_sku[sku] = row

    findings: list[tuple[str, str]] = []
    clean_items: list[str] = []
    stated_total = 0.0
    corrected_total = 0.0

    for idx, row in enumerate(schedule_rows, start=1):
        item_id = row["item_id"].strip()
        sku = row["sku"].strip()
        qty = parse_finite_float(row["qty"], f"qty (row {idx}, {item_id})")
        unit_cost = parse_finite_float(row["unit_cost_usd"], f"unit_cost_usd (row {idx}, {item_id})")
        line_total = parse_finite_float(row["line_total_usd"], f"line_total_usd (row {idx}, {item_id})")
        seat_h = parse_finite_float(row["seat_height_in"], f"seat_height_in (row {idx}, {item_id})")
        stc = parse_finite_float(row["acoustic_stc"], f"acoustic_stc (row {idx}, {item_id})")
        nrc = parse_finite_float(row["nrc_rating"], f"nrc_rating (row {idx}, {item_id})")
        finish = row["finish_code"].strip()
        cal133 = row["cal133_proof"].strip().upper()

        expected_total = qty * unit_cost
        stated_total += line_total
        corrected_total += expected_total

        item_has_issue = False

        if abs(expected_total - line_total) > 0.01:
            findings.append((
                "FFE-MATH-01",
                f"{item_id} ({sku}): bad line arithmetic: {qty:g} * ${unit_cost:,.2f} = ${expected_total:,.2f}, stated ${line_total:,.2f} (delta ${line_total - expected_total:+,.2f}).",
            ))
            item_has_issue = True

        idx_rec = index_by_sku.get(sku)
        if idx_rec is None:
            findings.append(("FFE-IDX-01", f"{item_id} ({sku}): SKU missing from Norma index snapshot."))
            item_has_issue = True
            continue

        status = idx_rec["status"].strip().lower()
        if status == "discontinued":
            disc_date = idx_rec["discontinued_date"].strip() or "date unstated"
            findings.append((
                "FFE-DISC-01",
                f"{item_id} ({sku}): discontinued SKU in Norma index (discontinued {disc_date}) and not approved in Standards v3.",
            ))
            item_has_issue = True
            continue

        std = APPROVED_STANDARDS.get(sku)
        if std is None:
            findings.append((
                "FFE-NEAR-01",
                f"{item_id} ({sku}): unapproved near-match SKU (status '{status}' in Norma index, not on Standards v3 approved list).",
            ))
            item_has_issue = True
            continue

        if std["seat_height_in"] > 0 and abs(seat_h - std["seat_height_in"]) > 0.01:
            findings.append((
                "FFE-DIM-01",
                f"{item_id} ({sku}): seat_height_in mismatch: schedule {seat_h:g} in vs required {std['seat_height_in']:g} in.",
            ))
            item_has_issue = True

        if finish != std["finish"]:
            findings.append((
                "FFE-FIN-01",
                f"{item_id} ({sku}): finish_code mismatch: schedule '{finish}' vs approved '{std['finish']}'.",
            ))
            item_has_issue = True

        if std["min_stc"] > 0 and stc < std["min_stc"]:
            findings.append((
                "FFE-STC-01",
                f"{item_id} ({sku}): acoustic shortfall: schedule STC {stc:g} vs minimum STC {std['min_stc']}.",
            ))
            item_has_issue = True

        if std["min_nrc"] > 0 and nrc < std["min_nrc"] - 1e-6:
            findings.append((
                "FFE-NRC-01",
                f"{item_id} ({sku}): acoustic shortfall: schedule NRC {nrc:.2f} vs minimum NRC {std['min_nrc']:.2f}.",
            ))
            item_has_issue = True

        if std["cal133_required"]:
            idx_cal = idx_rec["cal133_status"].strip().upper()
            if cal133 not in CAL133_VERIFIED_VALUES or idx_cal not in CAL133_VERIFIED_VALUES:
                findings.append((
                    "FFE-FIRE-01",
                    f"{item_id} ({sku}): unverified CAL 133 fire-rating proof (schedule='{cal133 or 'BLANK'}', Norma index='{idx_cal or 'BLANK'}'). Positive verified proof is required in both schedule and Norma index.",
                ))
                item_has_issue = True

        if not item_has_issue:
            clean_items.append(item_id)

    print(f"Checked {len(schedule_rows)} FF&E line items against {len(index_by_sku)} Norma index records.")
    print(f"Stated schedule total:    ${stated_total:,.2f}")
    print(f"Arithmetic-corrected total: ${corrected_total:,.2f} (delta ${corrected_total - stated_total:+,.2f})")
    print(f"Clean control items ({len(clean_items)}): {', '.join(clean_items) if clean_items else 'none'}")

    if findings:
        print(f"FAIL: Found {len(findings)} FF&E discrepancy(ies):")
        for fid, msg in findings:
            print(f"  [{fid}] {msg}")
        return 1

    print("PASS: No FF&E schedule discrepancies found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
