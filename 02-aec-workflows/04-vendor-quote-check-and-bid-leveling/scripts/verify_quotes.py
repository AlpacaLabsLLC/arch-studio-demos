#!/usr/bin/env python3
"""Deterministic verifier for Demo 04: Vendor Quote Check and Bid Leveling (Lever House 14F).

Stdlib-only. Checks:
- Required CSV headers, non-empty data rows, and finite numeric values (exit 2).
- Checks all three vendor quotes against bid_basis_requirements.csv for
  quantity deltas, line-extension math errors, unapproved SKU substitutions,
  freight/union install exclusions, omitted or excessive lead times, and TBD cells.
- Prints normalized bid-leveling totals and exits 1 on planted traps, 0 when clean.
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path

BASIS_HEADERS = [
    "item_code",
    "approved_sku",
    "description",
    "required_qty",
    "requires_union_install",
    "requires_freight",
    "max_lead_time_weeks",
]

QUOTE_HEADERS = [
    "vendor",
    "item_code",
    "quoted_sku",
    "description",
    "qty",
    "unit_price_usd",
    "stated_line_total_usd",
    "freight_included",
    "freight_usd",
    "union_install_included",
    "union_install_usd",
    "lead_time_weeks",
    "trim_status",
    "footnote",
]

QUOTE_FILES = [
    "quote_apex_interiors.csv",
    "quote_meridian_furnishings.csv",
    "quote_hudson_contract.csv",
]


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
    parser = argparse.ArgumentParser(description="Verify Lever House 14F vendor quotes and bid leveling.")
    parser.add_argument("--sandbox", type=Path, default=default_sandbox, help="Path to sandbox folder")
    parser.add_argument("--basis", type=Path, default=None, help="Override path to bid_basis_requirements.csv")
    parser.add_argument("--quote", type=Path, action="append", default=None, help="Override vendor quote CSV (repeatable)")
    args = parser.parse_args()

    sandbox = args.sandbox
    basis_path = args.basis if args.basis is not None else sandbox / "bid_basis_requirements.csv"
    quote_paths = args.quote if args.quote is not None else [sandbox / name for name in QUOTE_FILES]

    basis_rows = read_csv_rows(basis_path, BASIS_HEADERS)
    basis_by_code: dict[str, dict[str, object]] = {}
    for idx, row in enumerate(basis_rows, start=1):
        code = row["item_code"].strip()
        basis_by_code[code] = {
            "approved_sku": row["approved_sku"].strip(),
            "required_qty": parse_finite_float(row["required_qty"], f"required_qty (row {idx}, {code})"),
            "requires_union_install": row["requires_union_install"].strip().upper() == "YES",
            "requires_freight": row["requires_freight"].strip().upper() == "YES",
            "max_lead_time_weeks": parse_finite_float(row["max_lead_time_weeks"], f"max_lead_time_weeks (row {idx}, {code})"),
        }

    findings: list[tuple[str, str]] = []
    summaries: list[tuple[str, float, float, float, str, str, str]] = []

    for qpath in quote_paths:
        rows = read_csv_rows(qpath, QUOTE_HEADERS)
        vendor = rows[0]["vendor"].strip()
        stated_total = 0.0
        corrected_total = 0.0
        normalized_total = 0.0
        freight_ok = True
        install_ok = True
        union_excluded_note = ""
        lead_times_seen: set[str] = set()
        lead_time_missing = False
        seen_codes: set[str] = set()

        for idx, row in enumerate(rows, start=1):
            code = row["item_code"].strip()
            seen_codes.add(code)
            quoted_sku = row["quoted_sku"].strip()
            qty = parse_finite_float(row["qty"], f"qty ({vendor}, row {idx}, {code})")
            unit_price = parse_finite_float(row["unit_price_usd"], f"unit_price_usd ({vendor}, row {idx}, {code})")
            stated_line = parse_finite_float(row["stated_line_total_usd"], f"stated_line_total_usd ({vendor}, row {idx}, {code})")
            freight_usd = parse_finite_float(row["freight_usd"], f"freight_usd ({vendor}, row {idx}, {code})")
            install_usd = parse_finite_float(row["union_install_usd"], f"union_install_usd ({vendor}, row {idx}, {code})")

            expected_line = qty * unit_price
            stated_total += stated_line
            corrected_total += expected_line + freight_usd + install_usd

            if abs(expected_line - stated_line) > 0.01:
                findings.append((
                    "BID-MATH-01",
                    f"{vendor} {code}: line-extension error: {qty:g} * ${unit_price:,.2f} = ${expected_line:,.2f}, stated ${stated_line:,.2f} (delta ${stated_line - expected_line:+,.2f}).",
                ))

            basis = basis_by_code.get(code)
            if basis is None:
                findings.append(("BID-BASIS-01", f"{vendor} {code}: unexpected item_code not in bid basis."))
                normalized_total += expected_line + freight_usd + install_usd
                continue

            req_qty = float(basis["required_qty"])
            normalized_total += req_qty * unit_price + freight_usd + install_usd

            if quoted_sku != basis["approved_sku"]:
                findings.append((
                    "BID-SUB-01",
                    f"{vendor} {code}: unapproved SKU substitution '{quoted_sku}' (required '{basis['approved_sku']}').",
                ))

            if abs(qty - req_qty) > 1e-6:
                delta_qty = qty - req_qty
                delta_cost = (req_qty - qty) * unit_price
                findings.append((
                    "BID-QTY-01",
                    f"{vendor} {code}: quantity mismatch: quoted {qty:g} vs required {req_qty:g} ({delta_qty:+g} units; ${delta_cost:+,.2f} to normalize at quoted unit price).",
                ))

            if basis["requires_freight"] and row["freight_included"].strip().upper() != "YES":
                freight_ok = False
                findings.append(("BID-FRT-01", f"{vendor} {code}: freight excluded."))

            if basis["requires_union_install"] and row["union_install_included"].strip().upper() != "YES":
                install_ok = False
                fn = row["footnote"].strip()
                if "excluded" in fn.lower():
                    union_excluded_note = fn

            lt_raw = row["lead_time_weeks"].strip()
            if not lt_raw or lt_raw.upper() in {"TBD", "MISSING", "OMITTED", "N/A"}:
                lead_time_missing = True
            else:
                lt_val = parse_finite_float(lt_raw, f"lead_time_weeks ({vendor}, row {idx}, {code})")
                lead_times_seen.add(f"{lt_val:g}")
                if lt_val > float(basis["max_lead_time_weeks"]):
                    findings.append((
                        "BID-LT-01",
                        f"{vendor} {code}: lead time {lt_val:g} weeks exceeds max {float(basis['max_lead_time_weeks']):g} weeks.",
                    ))

            trim_status = row["trim_status"].strip().upper()
            if trim_status in {"TBD", "PENDING", "UNKNOWN", ""}:
                findings.append((
                    "BID-TBD-01",
                    f"{vendor} {code}: open '{trim_status or 'BLANK'}' cell on trim_status ({row['footnote'].strip()}).",
                ))

        missing_codes = sorted(set(basis_by_code.keys()) - seen_codes)
        if missing_codes:
            findings.append(("BID-MISS-01", f"{vendor}: missing required package item(s): {', '.join(missing_codes)}."))

        if not install_ok:
            note_suffix = f" Footnote: '{union_excluded_note}'" if union_excluded_note else ""
            findings.append((
                "BID-EXCL-01",
                f"{vendor}: union delivery and inside installation EXCLUDED from quote.{note_suffix}",
            ))

        if lead_time_missing:
            findings.append((
                "BID-SIL-01",
                f"{vendor}: lead_time_weeks omitted/blank (silence trap; do not guess lead time).",
            ))

        lt_summary = "OMITTED" if lead_time_missing else (",".join(sorted(lead_times_seen)) + " wk")
        summaries.append((
            vendor,
            stated_total,
            corrected_total,
            normalized_total,
            "YES" if freight_ok else "NO",
            "YES" if install_ok else "NO (EXCL)",
            lt_summary,
        ))

    print("Normalized Bid-Leveling Summary:")
    print(f"  {'Vendor':<22} {'Stated':>12} {'Corrected':>12} {'Normalized':>12} {'Frt':>4} {'Union':>10} {'Lead':>8}")
    for vendor, st, cr, nm, frt, uni, lt in summaries:
        print(f"  {vendor:<22} ${st:>11,.2f} ${cr:>11,.2f} ${nm:>11,.2f} {frt:>4} {uni:>10} {lt:>8}")

    if findings:
        print(f"\nFAIL: Found {len(findings)} bid-leveling discrepancy(ies):")
        for fid, msg in findings:
            print(f"  [{fid}] {msg}")
        return 1

    print("\nPASS: No vendor quote discrepancies found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
