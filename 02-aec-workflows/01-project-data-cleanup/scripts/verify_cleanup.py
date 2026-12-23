#!/usr/bin/env python3
"""Deterministic verifier for Demo 01: Project Data Cleanup (Lever House 14F).

Stdlib-only. Checks:
- Required CSV headers, non-empty data rows, and finite numeric area values
  (exit code 2 on malformed/empty/non-finite input).
- Superseded standards file presence and headers, duplicate room_ids,
  non-canonical area units, superseded standards references, mismatched
  effective dates, and TBD/missing headcount entries (exit code 1 when
  planted traps are present, exit code 0 when clean).
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED_HEADERS = [
    "room_id",
    "room_name",
    "area_value",
    "area_unit",
    "headcount",
    "source_file",
    "standards_ref",
    "effective_date",
    "status_note",
]

CURRENT_STD_FILE = "LeverHouse_Standards_v3_current.md"
SUPERSEDED_STD_FILE = "LeverHouse_Standards_COPY_old_v2.md"
CURRENT_EFFECTIVE_DATE = "2026-09-15"
CANONICAL_UNIT = "sf"
SQM_TO_SF = 10.7639


def read_csv_rows(csv_path: Path) -> list[dict[str, str]]:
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
    missing = [h for h in REQUIRED_HEADERS if h not in actual_headers]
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
    except (ValueError, AttributeError) as exc:
        print(f"INPUT ERROR: Non-numeric {label}: {raw!r}", file=sys.stderr)
        sys.exit(2)
    if not math.isfinite(value):
        print(f"INPUT ERROR: Non-finite {label}: {raw!r}", file=sys.stderr)
        sys.exit(2)
    return value


def main() -> int:
    default_sandbox = Path(__file__).resolve().parent.parent / "sandbox"
    parser = argparse.ArgumentParser(description="Verify Lever House 14F project intake data.")
    parser.add_argument("--sandbox", type=Path, default=default_sandbox, help="Path to sandbox folder")
    parser.add_argument("--csv", type=Path, default=None, help="Override path to room_program_raw.csv")
    args = parser.parse_args()

    sandbox = args.sandbox
    csv_path = args.csv if args.csv is not None else sandbox / "room_program_raw.csv"

    rows = read_csv_rows(csv_path)
    findings: list[tuple[str, str]] = []

    # 1. File-level standards check
    v3_path = sandbox / CURRENT_STD_FILE
    v2_path = sandbox / SUPERSEDED_STD_FILE
    if v3_path.is_file():
        v3_text = v3_path.read_text(encoding="utf-8")
        if f"Effective Date: `{CURRENT_EFFECTIVE_DATE}`" not in v3_text and CURRENT_EFFECTIVE_DATE not in v3_text:
            findings.append(("TRAP-FILE-00", f"{CURRENT_STD_FILE} missing expected effective date {CURRENT_EFFECTIVE_DATE}"))
    if v2_path.is_file():
        v2_text = v2_path.read_text(encoding="utf-8")
        status_note = "Status: SUPERSEDED" if "SUPERSEDED" in v2_text else "unmarked legacy copy"
        findings.append((
            "TRAP-FILE-01",
            f"Superseded standards file present in intake: {SUPERSEDED_STD_FILE} ({status_note}) alongside {CURRENT_STD_FILE}.",
        ))

    # 2. Row-level validation & duplicate tracking
    room_occurrences: dict[str, list[int]] = defaultdict(list)
    unique_area_sf: dict[str, float] = {}
    dup_counter = 0
    unit_counter = 0
    std_counter = 0
    date_counter = 0
    miss_counter = 0

    for idx, row in enumerate(rows, start=1):
        room_id = row["room_id"].strip()
        room_name = row["room_name"].strip()
        area_val = parse_finite_float(row["area_value"], f"area_value (row {idx}, room {room_id})")
        if area_val < 0:
            print(f"INPUT ERROR: Negative area_value (row {idx}, room {room_id}): {area_val}", file=sys.stderr)
            sys.exit(2)
        unit = row["area_unit"].strip()
        headcount = row["headcount"].strip()
        std_ref = row["standards_ref"].strip()
        eff_date = row["effective_date"].strip()

        room_occurrences[room_id].append(idx)

        if unit != CANONICAL_UNIT:
            unit_counter += 1
            extra = f" (~{area_val * SQM_TO_SF:.2f} sf)" if unit == "sqm" else ""
            findings.append((
                f"TRAP-UNIT-{unit_counter:02d}",
                f"Row {idx} room {room_id} ({room_name}): non-canonical area_unit '{unit}' (value={area_val}{extra}).",
            ))

        if std_ref != CURRENT_STD_FILE:
            std_counter += 1
            findings.append((
                f"TRAP-STD-{std_counter:02d}",
                f"Row {idx} room {room_id} ({room_name}): superseded/invalid standards_ref '{std_ref}' (effective_date={eff_date}).",
            ))
        elif eff_date != CURRENT_EFFECTIVE_DATE:
            date_counter += 1
            findings.append((
                f"TRAP-DATE-{date_counter:02d}",
                f"Row {idx} room {room_id} ({room_name}): standards_ref '{std_ref}' has mismatched effective_date '{eff_date}' (expected {CURRENT_EFFECTIVE_DATE}).",
            ))

        if not headcount or headcount.upper() in {"TBD", "MISSING", "UNKNOWN", "N/A"}:
            miss_counter += 1
            findings.append((
                f"TRAP-MISS-{miss_counter:02d}",
                f"Row {idx} room {room_id} ({room_name}): missing/unknown headcount '{headcount or 'BLANK'}' (preserve as TBD).",
            ))
        else:
            hc_val = parse_finite_float(headcount, f"headcount (row {idx}, room {room_id})")
            if hc_val < 0:
                print(f"INPUT ERROR: Negative headcount (row {idx}, room {room_id}): {hc_val}", file=sys.stderr)
                sys.exit(2)

        if room_id not in unique_area_sf:
            unique_area_sf[room_id] = area_val * SQM_TO_SF if unit == "sqm" else area_val

    dup_findings: list[tuple[str, str]] = []
    for room_id, line_nums in sorted(room_occurrences.items()):
        if len(line_nums) > 1:
            dup_counter += 1
            dup_findings.append((
                f"TRAP-DUP-{dup_counter:02d}",
                f"Duplicate room_id '{room_id}' appears {len(line_nums)} times (data rows {line_nums}).",
            ))

    # Order findings consistently with ANSWER-KEY.md
    ordered_findings = (
        [f for f in findings if f[0].startswith("TRAP-FILE-")]
        + dup_findings
        + [f for f in findings if f[0].startswith("TRAP-UNIT-")]
        + [f for f in findings if f[0].startswith("TRAP-STD-")]
        + [f for f in findings if f[0].startswith("TRAP-DATE-")]
        + [f for f in findings if f[0].startswith("TRAP-MISS-")]
    )

    total_sf = sum(unique_area_sf.values())
    print(f"Checked {len(rows)} data rows ({len(unique_area_sf)} unique rooms) in {csv_path}")
    print(f"Normalized unique floor area estimate: {total_sf:,.2f} sf")

    if ordered_findings:
        print(f"FAIL: Found {len(ordered_findings)} discrepancy(ies):")
        for trap_id, message in ordered_findings:
            print(f"  [{trap_id}] {message}")
        return 1

    print("PASS: No project data cleanup discrepancies found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
