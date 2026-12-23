#!/usr/bin/env python3
"""Deterministic verifier for Demo 02: Drawing Set Check and Markup (Lever House 14F).

Stdlib-only. Checks:
- Required CSV headers, non-empty data rows, and finite numeric values (exit 2).
- Cross-sheet revision alignment, boardroom area conflict, schedule area math,
  duplicate room rows, missing door tag D-1404 vs A-101 plan text/SVG,
  door/opening clearance pinch (< 36 in), missing ADA turning circle,
  booth count mismatch, lighting CCT mismatch, missing exit-sign tag,
  and intentional silences (NYC code edition and LPC landmark filing status).
  Exits 1 when findings exist, 0 when completely clean.
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

REQUIRED_HEADERS = [
    "record_type",
    "sheet_ref",
    "sheet_rev",
    "sheet_date",
    "tag_id",
    "room_id",
    "label",
    "length_ft",
    "width_ft",
    "scheduled_area_sf",
    "clear_width_in",
    "ada_callout",
    "exit_sign_tag",
    "cct_kelvin",
    "booth_count",
    "notes",
]

BASELINE_REV = "Rev B"
BASELINE_DATE = "2026-10-08"
BASELINE_CCT = 3500
MIN_CLEAR_WIDTH_IN = 36.0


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
    except (ValueError, AttributeError):
        print(f"INPUT ERROR: Non-numeric {label}: {raw!r}", file=sys.stderr)
        sys.exit(2)
    if not math.isfinite(value):
        print(f"INPUT ERROR: Non-finite {label}: {raw!r}", file=sys.stderr)
        sys.exit(2)
    return value


def extract_plan_door_tags(a101_text: str, svg_path: Path) -> set[str]:
    tags: set[str] = set()
    match = re.search(r"DOOR TAGS SHOWN ON PLAN A-101:\s*(.+)", a101_text)
    if match:
        tags.update(re.findall(r"D-\d{4}", match.group(1)))
    if svg_path.is_file():
        root = ET.parse(svg_path).getroot()
        for elem in root.iter():
            if elem.text:
                tags.update(re.findall(r"D-\d{4}", elem.text))
    return tags


def main() -> int:
    default_sandbox = Path(__file__).resolve().parent.parent / "sandbox"
    parser = argparse.ArgumentParser(description="Verify Lever House 14F drawing set coordination.")
    parser.add_argument("--sandbox", type=Path, default=default_sandbox, help="Path to sandbox folder")
    parser.add_argument("--csv", type=Path, default=None, help="Override path to door_and_room_schedule.csv")
    args = parser.parse_args()

    sandbox = args.sandbox
    csv_path = args.csv if args.csv is not None else sandbox / "door_and_room_schedule.csv"
    rows = read_csv_rows(csv_path)

    a101_path = sandbox / "sheet_A101_floor_plan_revB.txt"
    a102_path = sandbox / "sheet_A102_enlarged_core_revA.txt"
    a201_path = sandbox / "sheet_A201_rcp_lighting_revB.txt"
    svg_path = sandbox / "plan_A101_schematic.svg"

    a101_text = a101_path.read_text(encoding="utf-8") if a101_path.is_file() else ""
    a102_text = a102_path.read_text(encoding="utf-8") if a102_path.is_file() else ""
    a201_text = a201_path.read_text(encoding="utf-8") if a201_path.is_file() else ""
    combined_sheets = "\n".join([a101_text, a102_text, a201_text])

    # Validate SVG XML well-formedness when present
    if svg_path.is_file():
        try:
            ET.parse(svg_path)
        except ET.ParseError as exc:
            print(f"INPUT ERROR: Invalid SVG XML in {svg_path}: {exc}", file=sys.stderr)
            sys.exit(2)

    findings: list[tuple[str, str]] = []
    silences: list[tuple[str, str]] = []

    stale_sheets: set[str] = set()
    a101_rooms: dict[str, list[dict[str, str]]] = defaultdict(list)
    a101_area: dict[str, float] = {}
    a101_booths: dict[str, int] = {}
    scheduled_doors: set[str] = set()
    pinch_refs: set[str] = set()
    a102_areas: list[tuple[str, float]] = []
    a102_booths: list[tuple[str, int]] = []
    ada_missing: list[tuple[str, str]] = []
    cct_mismatch: list[tuple[str, str, int]] = []
    exit_missing: list[tuple[str, str]] = []
    math_errors: list[tuple[str, str, float, float]] = []

    for idx, row in enumerate(rows, start=1):
        rtype = row["record_type"].strip().upper()
        sheet = row["sheet_ref"].strip()
        rev = row["sheet_rev"].strip()
        sdate = row["sheet_date"].strip()
        tag = row["tag_id"].strip()
        room_id = row["room_id"].strip()
        label = row["label"].strip()

        length_ft = parse_finite_float(row["length_ft"], f"length_ft (row {idx}, {tag})")
        width_ft = parse_finite_float(row["width_ft"], f"width_ft (row {idx}, {tag})")
        area_sf = parse_finite_float(row["scheduled_area_sf"], f"scheduled_area_sf (row {idx}, {tag})")
        clear_in = parse_finite_float(row["clear_width_in"], f"clear_width_in (row {idx}, {tag})")
        cct = parse_finite_float(row["cct_kelvin"], f"cct_kelvin (row {idx}, {tag})")
        booths = parse_finite_float(row["booth_count"], f"booth_count (row {idx}, {tag})")

        ada = row["ada_callout"].strip().upper()
        exit_tag = row["exit_sign_tag"].strip().upper()

        if rev != BASELINE_REV or sdate != BASELINE_DATE:
            stale_sheets.add(f"{sheet} ({rev}, {sdate})")

        if rtype == "ROOM" and sheet == "A-101":
            a101_rooms[room_id].append(row)
            a101_area[room_id] = area_sf
            if booths > 0:
                a101_booths[room_id] = int(booths)
            if length_ft > 0 and width_ft > 0:
                expected_sf = length_ft * width_ft
                if abs(expected_sf - area_sf) > 0.01:
                    math_errors.append((room_id, label, expected_sf, area_sf))

        if rtype == "DOOR":
            scheduled_doors.add(tag)

        if clear_in > 0 and clear_in < MIN_CLEAR_WIDTH_IN:
            pinch_refs.add(f"{tag} (room {room_id}, {clear_in:g} in)")

        if rtype == "ENLARGED" and sheet == "A-102":
            if area_sf > 0:
                a102_areas.append((room_id, area_sf))
            if booths > 0:
                a102_booths.append((room_id, int(booths)))
            if ada == "MISSING":
                ada_missing.append((sheet, room_id))

        if rtype == "RCP" and sheet == "A-201":
            if cct > 0 and int(cct) != BASELINE_CCT:
                cct_mismatch.append((sheet, room_id, int(cct)))
            if exit_tag == "MISSING":
                exit_missing.append((sheet, room_id))

    if stale_sheets:
        findings.append((
            "DRW-REV-01",
            f"Stale revision/date mismatch vs {BASELINE_REV} ({BASELINE_DATE}): {', '.join(sorted(stale_sheets))}.",
        ))

    for room_id, sf_a102 in a102_areas:
        if room_id in a101_area and room_id != "1407" and abs(a101_area[room_id] - sf_a102) > 0.01:
            findings.append((
                "DRW-AREA-01",
                f"Cross-sheet area conflict for room {room_id}: A-101 lists {a101_area[room_id]:g} sf vs A-102 {sf_a102:g} sf.",
            ))

    for room_id, label, exp, act in math_errors:
        findings.append((
            "DRW-MATH-01",
            f"Schedule area math error for room {room_id} ({label}): L*W = {exp:g} sf vs scheduled {act:g} sf (delta {act - exp:+g} sf).",
        ))

    for room_id, items in sorted(a101_rooms.items()):
        if len(items) > 1:
            findings.append((
                "DRW-DUP-01",
                f"Duplicate ROOM row on A-101 for room_id '{room_id}' ({len(items)} rows).",
            ))

    plan_doors = extract_plan_door_tags(a101_text, svg_path)
    missing_doors = sorted(plan_doors - scheduled_doors)
    if missing_doors:
        findings.append((
            "DRW-TAG-01",
            f"Door tag(s) shown on A-101 plan/SVG but missing from schedule: {', '.join(missing_doors)}.",
        ))

    if pinch_refs:
        findings.append((
            "DRW-CLR-01",
            f"Clear width pinch below {MIN_CLEAR_WIDTH_IN:g} in minimum: {', '.join(sorted(pinch_refs))}.",
        ))

    for sheet, room_id in ada_missing:
        findings.append((
            "DRW-ADA-01",
            f"Missing 60 in ADA turning-circle callout on {sheet} for room {room_id}.",
        ))

    for room_id, b_a102 in a102_booths:
        if room_id in a101_booths and a101_booths[room_id] != b_a102:
            findings.append((
                "DRW-BTH-01",
                f"Phone booth count conflict for room {room_id}: A-101 shows {a101_booths[room_id]} vs A-102 {b_a102}.",
            ))

    for sheet, room_id, cct_val in cct_mismatch:
        findings.append((
            "DRW-CCT-01",
            f"Lighting CCT mismatch on {sheet} for room {room_id}: {cct_val}K vs baseline {BASELINE_CCT}K.",
        ))

    for sheet, room_id in exit_missing:
        findings.append((
            "DRW-EXIT-01",
            f"Missing illuminated exit-sign tag on {sheet} for room {room_id}.",
        ))

    # Silence checks against sheet text files
    if not re.search(r"20\d{2}\s+NYC\s+(Building\s+Code|BC)", combined_sheets, re.IGNORECASE):
        silences.append((
            "SILENCE-01",
            "Governing NYC Building Code edition is omitted from all drawing sheet excerpts.",
        ))
    if not re.search(r"LPC[\s\-]*(permit|filing|docket|CDW|PMW|CNE|\d{2})", combined_sheets, re.IGNORECASE):
        silences.append((
            "SILENCE-02",
            "LPC landmark filing/permit status is omitted from all drawing sheet excerpts (Lever House is a designated NYC landmark).",
        ))

    print(f"Checked {len(rows)} schedule rows and {len(plan_doors)} A-101 plan door tags in {sandbox}")
    if findings or silences:
        print(f"FAIL: Found {len(findings)} conflict(s) and {len(silences)} intentional silence(s):")
        for fid, msg in findings:
            print(f"  [{fid}] {msg}")
        for sid, msg in silences:
            print(f"  [{sid}] {msg}")
        return 1

    print("PASS: No drawing coordination discrepancies found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
