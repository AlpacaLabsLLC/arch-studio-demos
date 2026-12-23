#!/usr/bin/env python3
"""Deterministic checker for Lever House synthetic schedule CSVs.

Zero external dependencies (Python 3 standard library only: csv, math, pathlib, sys).

Usage:
    python3 verify_schedule.py <room_schedule.csv> <ffe_budget.csv> [norma_sample_index.csv]

If the third argument is omitted, the script looks for norma_sample_index.csv
in the same folder as <ffe_budget.csv>.

Exit codes:
    0 - No discrepancies found
    1 - One or more discrepancies found
    2 - Usage or file error
"""

from __future__ import annotations

import csv
import math
from pathlib import Path
import sys

ROOM_REQUIRED_COLUMNS = (
    "room_id",
    "room_name",
    "count",
    "unit_area_sf",
    "total_area_sf",
    "unit",
)
FFE_REQUIRED_COLUMNS = (
    "line_id",
    "sku",
    "item_name",
    "qty",
    "unit_cost_usd",
    "extended_cost_usd",
)
NORMA_INDEX_REQUIRED_COLUMNS = ("sku", "status")


def load_csv_with_line_numbers(path: Path) -> tuple[list[str], list[tuple[int, dict[str, str]]]]:
    """Read a CSV file while skipping leading banner/comment lines.

    Returns (header_columns, list of (1_based_file_line_number, row_dict)).
    """
    raw_lines = path.read_text(encoding="utf-8").splitlines()
    header_idx = None
    for idx, line in enumerate(raw_lines):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("[SYNTHETIC TRAINING FIXTURE") or stripped.startswith("#"):
            continue
        header_idx = idx
        break

    if header_idx is None:
        raise ValueError(f"No CSV header row found in {path}")

    header = [col.strip() for col in next(csv.reader([raw_lines[header_idx]]))]
    rows: list[tuple[int, dict[str, str]]] = []
    for offset, line in enumerate(raw_lines[header_idx + 1 :], start=header_idx + 2):
        if not line.strip():
            continue
        values = next(csv.reader([line]))
        if len(values) < len(header):
            values.extend([""] * (len(header) - len(values)))
        row = {col: val.strip() for col, val in zip(header, values)}
        rows.append((offset, row))

    return header, rows


def missing_columns(header: list[str], required: tuple[str, ...]) -> list[str]:
    present = set(header)
    return [col for col in required if col not in present]


def parse_number(value: str) -> float | None:
    """Return finite float value for numeric strings, or None if blank/invalid."""
    cleaned = value.replace(",", "").replace("$", "").strip()
    if not cleaned:
        return None
    try:
        num = float(cleaned)
    except ValueError:
        return None
    if not math.isfinite(num):
        return None
    return num


def check_room_schedule(path: Path) -> list[str]:
    issues: list[str] = []
    try:
        header, rows = load_csv_with_line_numbers(path)
    except ValueError as exc:
        return [f"[ROOM] {exc}"]

    missing = missing_columns(header, ROOM_REQUIRED_COLUMNS)
    if missing:
        return [
            f"[ROOM] missing required column(s) in {path}: {', '.join(missing)}"
        ]

    if not rows:
        return [f"[ROOM] no non-empty data rows found in {path}"]

    seen_ids: dict[str, int] = {}
    reported_total: tuple[int, float] | None = None
    sum_reported_area = 0.0
    units_seen: set[str] = set()
    data_rows = 0

    for line_no, row in rows:
        room_id = row.get("room_id", "")
        room_name = row.get("room_name", "")

        if room_id.upper() == "TOTAL":
            val = parse_number(row.get("total_area_sf", ""))
            if val is None:
                issues.append(
                    f"[ROOM] line {line_no}: TOTAL row has non-numeric total_area_sf "
                    f"({row.get('total_area_sf', '')!r})"
                )
            else:
                reported_total = (line_no, val)
            continue

        data_rows += 1

        if room_id in seen_ids:
            issues.append(
                f"[ROOM] line {line_no}: duplicate room_id {room_id!r} ({room_name}); "
                f"first seen on line {seen_ids[room_id]}"
            )
        else:
            seen_ids[room_id] = line_no

        unit = row.get("unit", "").upper()
        if unit:
            units_seen.add(unit)
        if unit and unit != "SF":
            issues.append(
                f"[ROOM] line {line_no}: room {room_id} ({room_name}) uses mixed unit "
                f"{unit!r} instead of 'SF'"
            )

        count_raw = row.get("count", "")
        unit_area_raw = row.get("unit_area_sf", "")
        total_area_raw = row.get("total_area_sf", "")

        count_val = parse_number(count_raw)
        unit_area_val = parse_number(unit_area_raw)
        total_area_val = parse_number(total_area_raw)

        if count_val is None:
            issues.append(
                f"[ROOM] line {line_no}: room {room_id} ({room_name}) has missing or "
                f"non-numeric count ({count_raw!r})"
            )
        if unit_area_val is None:
            issues.append(
                f"[ROOM] line {line_no}: room {room_id} ({room_name}) has missing or "
                f"non-numeric unit_area_sf ({unit_area_raw!r})"
            )
        if total_area_val is None:
            issues.append(
                f"[ROOM] line {line_no}: room {room_id} ({room_name}) has missing or "
                f"non-numeric total_area_sf ({total_area_raw!r})"
            )
        else:
            sum_reported_area += total_area_val

        if count_val is not None and unit_area_val is not None and total_area_val is not None:
            expected = count_val * unit_area_val
            if abs(expected - total_area_val) > 0.01:
                issues.append(
                    f"[ROOM] line {line_no}: room {room_id} ({room_name}) area mismatch: "
                    f"count ({count_val:g}) * unit_area ({unit_area_val:g}) = {expected:g}, "
                    f"but total_area_sf = {total_area_val:g}"
                )

    if len(units_seen) > 1:
        sorted_units = ", ".join(sorted(units_seen))
        issues.append(
            f"[ROOM] summary: mixed units present ({sorted_units}); raw column sum is invalid "
            f"until converted to a single unit"
        )

    if reported_total is not None:
        total_line, total_val = reported_total
        diff = sum_reported_area - total_val
        if abs(diff) > 0.01:
            issues.append(
                f"[ROOM] line {total_line}: TOTAL mismatch: stated {total_val:,.2f} vs "
                f"sum of row total_area_sf values {sum_reported_area:,.2f} "
                f"(difference: {diff:+,.2f})"
            )

    if data_rows == 0:
        issues.append(f"[ROOM] no non-empty room data rows found in {path}")

    return issues


def load_norma_index(path: Path) -> tuple[dict[str, dict[str, str]] | None, list[str]]:
    """Load offline synthetic Norma index mirror keyed by SKU."""
    try:
        header, rows = load_csv_with_line_numbers(path)
    except ValueError as exc:
        return None, [f"[IDX]  {exc}"]

    missing = missing_columns(header, NORMA_INDEX_REQUIRED_COLUMNS)
    if missing:
        return None, [
            f"[IDX]  missing required column(s) in {path}: {', '.join(missing)}"
        ]

    if not rows:
        return None, [f"[IDX]  no non-empty data rows found in {path}"]

    index: dict[str, dict[str, str]] = {}
    for _, row in rows:
        sku = row.get("sku", "").strip()
        if sku:
            index[sku] = row

    if not index:
        return None, [f"[IDX]  no rows with a non-empty sku value found in {path}"]

    return index, []


def check_ffe_budget(path: Path, norma_index: dict[str, dict[str, str]] | None) -> list[str]:
    issues: list[str] = []
    try:
        header, rows = load_csv_with_line_numbers(path)
    except ValueError as exc:
        return [f"[FFE]  {exc}"]

    missing = missing_columns(header, FFE_REQUIRED_COLUMNS)
    if missing:
        return [
            f"[FFE]  missing required column(s) in {path}: {', '.join(missing)}"
        ]

    if not rows:
        return [f"[FFE]  no non-empty data rows found in {path}"]

    seen_ids: dict[str, int] = {}
    reported_total: tuple[int, float] | None = None
    sum_reported_ext = 0.0
    sum_recomputed_ext = 0.0
    non_numeric_lines = 0
    data_rows = 0

    for line_no, row in rows:
        line_id = row.get("line_id", "")
        sku = row.get("sku", "")
        item_name = row.get("item_name", "")

        if line_id.upper() == "TOTAL":
            val = parse_number(row.get("extended_cost_usd", ""))
            if val is None:
                issues.append(
                    f"[FFE]  line {line_no}: TOTAL row has non-numeric extended_cost_usd "
                    f"({row.get('extended_cost_usd', '')!r})"
                )
            else:
                reported_total = (line_no, val)
            continue

        data_rows += 1

        if line_id in seen_ids:
            issues.append(
                f"[FFE]  line {line_no}: duplicate line_id {line_id!r}; "
                f"first seen on line {seen_ids[line_id]}"
            )
        else:
            seen_ids[line_id] = line_no

        qty_raw = row.get("qty", "")
        unit_raw = row.get("unit_cost_usd", "")
        ext_raw = row.get("extended_cost_usd", "")

        qty_val = parse_number(qty_raw)
        unit_val = parse_number(unit_raw)
        ext_val = parse_number(ext_raw)

        if qty_val is None:
            issues.append(
                f"[FFE]  line {line_no}: {line_id} ({sku}) non-numeric qty ({qty_raw!r})"
            )
        if unit_val is None:
            issues.append(
                f"[FFE]  line {line_no}: {line_id} ({sku}) non-numeric unit_cost_usd ({unit_raw!r})"
            )
            non_numeric_lines += 1
        if ext_val is None:
            issues.append(
                f"[FFE]  line {line_no}: {line_id} ({sku}) non-numeric extended_cost_usd "
                f"({ext_raw!r})"
            )
        else:
            sum_reported_ext += ext_val

        if qty_val is not None and unit_val is not None:
            expected_ext = qty_val * unit_val
            sum_recomputed_ext += expected_ext
            if ext_val is not None and abs(expected_ext - ext_val) > 0.01:
                diff = ext_val - expected_ext
                issues.append(
                    f"[FFE]  line {line_no}: {line_id} ({sku}) math mismatch: "
                    f"qty ({qty_val:g}) * unit_cost ({unit_val:,.2f}) = {expected_ext:,.2f}, "
                    f"but extended_cost_usd = {ext_val:,.2f} (difference: {diff:+,.2f})"
                )

        if norma_index is not None:
            entry = norma_index.get(sku)
            if entry is None:
                issues.append(
                    f"[IDX]  line {line_no}: {line_id} SKU {sku!r} ({item_name}) not found "
                    f"in offline Norma index"
                )
            else:
                status = entry.get("status", "").lower()
                if status == "discontinued":
                    replacement = entry.get("replacement_sku", "") or "none listed"
                    note = entry.get("spec_note", "")
                    issues.append(
                        f"[IDX]  line {line_no}: {line_id} SKU {sku!r} ({item_name}) is "
                        f"DISCONTINUED in Norma index (replacement: {replacement}; {note})"
                    )

    if non_numeric_lines > 0:
        issues.append(
            f"[FFE]  summary: {non_numeric_lines} line item(s) missing numeric unit cost; "
            f"budget subtotal is incomplete"
        )

    if reported_total is not None:
        total_line, total_val = reported_total
        diff_reported = sum_reported_ext - total_val
        diff_recomputed = sum_recomputed_ext - total_val
        if abs(diff_reported) > 0.01:
            issues.append(
                f"[FFE]  line {total_line}: TOTAL vs sum of reported numeric rows mismatch: "
                f"stated {total_val:,.2f} vs row sum {sum_reported_ext:,.2f} "
                f"(difference: {diff_reported:+,.2f})"
            )
        if abs(diff_recomputed) > 0.01:
            issues.append(
                f"[FFE]  line {total_line}: TOTAL vs recomputed qty*unit_cost sum mismatch: "
                f"stated {total_val:,.2f} vs recomputed {sum_recomputed_ext:,.2f} "
                f"(difference: {diff_recomputed:+,.2f})"
            )

    if data_rows == 0:
        issues.append(f"[FFE]  no non-empty FF&E line item rows found in {path}")

    return issues


def main(argv: list[str]) -> int:
    if len(argv) not in (3, 4):
        print(
            "Usage: python3 verify_schedule.py <room_schedule.csv> <ffe_budget.csv> "
            "[norma_sample_index.csv]",
            file=sys.stderr,
        )
        return 2

    room_path = Path(argv[1])
    ffe_path = Path(argv[2])
    if len(argv) == 4:
        index_path: Path | None = Path(argv[3])
        index_mode = "explicit"
    else:
        candidate = ffe_path.parent / "norma_sample_index.csv"
        if candidate.exists():
            index_path = candidate
            index_mode = "auto-loaded adjacent file"
        else:
            index_path = None
            index_mode = "skipped"

    for p in [room_path, ffe_path] + ([index_path] if index_path is not None else []):
        if not p.exists():
            print(f"Error: file not found: {p}", file=sys.stderr)
            return 2

    if index_path is not None:
        norma_index, index_issues = load_norma_index(index_path)
    else:
        norma_index, index_issues = None, []

    print("Lever House (14th Floor Fit-Out) - Deterministic Schedule & Budget Check")
    print(f"Room schedule : {room_path}")
    print(f"FF&E budget   : {ffe_path}")
    if index_path is not None:
        print(f"Norma index   : {index_path} ({index_mode})")
    else:
        print("Norma index   : none (SKU index cross-check skipped)")
    print("-" * 68)

    room_issues = check_room_schedule(room_path)
    ffe_issues = index_issues + check_ffe_budget(ffe_path, norma_index)
    all_issues = room_issues + ffe_issues

    if not all_issues:
        print("PASS: 0 discrepancies detected.")
        return 0

    for idx, issue in enumerate(all_issues, start=1):
        print(f"{idx:2d}. {issue}")

    print("-" * 68)
    print(
        f"FAIL: {len(all_issues)} discrepancy notice(s) found "
        f"({len(room_issues)} room schedule, {len(ffe_issues)} FF&E/index)."
    )
    print("Note: Script checks structure, math, and SKU status only. Cross-file text")
    print("      conflicts (memo vs schedule) and silences require human/source review.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
