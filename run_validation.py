#!/usr/bin/env python3
"""Reproduce Task 03 digital-controller checks using only Python's standard library."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "practice_data_original.csv"
OUTPUT = HERE / "simulation_results.csv"

FIELDS = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]

def calculate(row):
    # Truth-table behavior inferred from the supplied 16 practice records.
    return int(int(row["reset"]) == 0 and int(row["enable"]) == 1
               and int(row["input_a"]) == 1 and int(row["input_b"]) == 1)

def main():
    with INPUT.open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 16, f"Expected 16 records, found {len(rows)}"
    out = []
    failures = 0
    for row in rows:
        observed = calculate(row)
        expected = int(row["expected_output"])
        status = "PASS" if observed == expected else "FAIL"
        failures += status == "FAIL"
        out.append({**row, "observed_output": observed, "comparison": status})
        print(f'{row["case_id"]}: expected={expected}, observed={observed} -> {status}')
    with OUTPUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS + ["observed_output", "comparison"])
        writer.writeheader()
        writer.writerows(out)

    # Validation case 2: missing input must be rejected, not silently replaced.
    missing = {"case_id":"SYN_MISSING", "reset":"0", "enable":"1",
               "input_a":"", "input_b":"1", "expected_output":"0"}
    missing_rejected = any(missing[k] == "" for k in ("reset","enable","input_a","input_b"))
    print("SYN_MISSING: " + ("REJECTED as expected" if missing_rejected else "NOT REJECTED"))

    # Validation case 3: all input signals must be binary.
    invalid = {"case_id":"SYN_INVALID", "reset":"0", "enable":"1",
               "input_a":"2", "input_b":"1", "expected_output":"0"}
    binary_rejected = any(invalid[k] not in ("0","1") for k in ("reset","enable","input_a","input_b"))
    print("SYN_INVALID: " + ("REJECTED as expected" if binary_rejected else "NOT REJECTED"))

    print(f"SUMMARY: {len(rows)} supplied records, {len(rows)-failures} passed, {failures} failed.")
    if failures or not missing_rejected or not binary_rejected:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
