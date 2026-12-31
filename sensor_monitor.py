#!/usr/bin/env python3
"""Validate and demonstrate the simulated sensor CSV interface."""
import argparse
import csv
import json
import math
from datetime import datetime
from pathlib import Path

EXPECTED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
UNITS = {"voltage": "V", "current": "A", "temperature": "°C"}
STATUSES = {"open", "pending", "closed"}

def validate_rows(rows, fieldnames):
    errors = []
    if fieldnames != EXPECTED_FIELDS:
        errors.append(f"Header must be exactly: {','.join(EXPECTED_FIELDS)}")
        return errors, []

    seen = set()
    output = []
    for line, row in enumerate(rows, start=2):
        prefix = f"line {line}"
        for field in EXPECTED_FIELDS:
            if row.get(field) is None or str(row[field]).strip() == "":
                errors.append(f"{prefix}: missing required field '{field}'")
        if any(row.get(f) is None or str(row[f]).strip() == "" for f in EXPECTED_FIELDS):
            continue

        sid = row["sample_id"].strip()
        if sid in seen:
            errors.append(f"{prefix}: duplicate sample_id '{sid}'")
        seen.add(sid)

        try:
            ts = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
            if ts.tzinfo is None or ts.utcoffset() is None:
                raise ValueError("timezone required")
        except ValueError:
            errors.append(f"{prefix}: timestamp must be timezone-aware ISO 8601")

        sensor = row["sensor"].strip()
        if sensor not in UNITS:
            errors.append(f"{prefix}: unsupported sensor '{sensor}'")

        status = row["status"].strip()
        if status not in STATUSES:
            errors.append(f"{prefix}: unsupported status '{status}'")

        nums = {}
        for field in ("value", "threshold"):
            try:
                number = float(row[field])
                if not math.isfinite(number) or number < 0:
                    raise ValueError()
                nums[field] = number
            except ValueError:
                errors.append(f"{prefix}: '{field}' must be a finite non-negative number")

        if sensor in UNITS and "value" in nums and "threshold" in nums:
            out = dict(row)
            out["unit"] = UNITS[sensor]
            out["threshold_exceeded"] = str(nums["value"] >= nums["threshold"]).lower()
            output.append(out)
    return errors, output

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="Input CSV")
    parser.add_argument("-o", "--output", help="Output CSV (written only when valid)")
    args = parser.parse_args()
    fields, rows = read_csv(args.input)
    errors, output = validate_rows(rows, fields)
    result = {"valid": not errors, "records_read": len(rows), "errors": errors}
    print(json.dumps(result, indent=2))
    if errors:
        raise SystemExit(1)
    if args.output:
        out_fields = EXPECTED_FIELDS + ["unit", "threshold_exceeded"]
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=out_fields)
            writer.writeheader()
            writer.writerows(output)

if __name__ == "__main__":
    main()
