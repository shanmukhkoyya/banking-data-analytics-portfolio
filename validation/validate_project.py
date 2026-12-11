"""Verify the supplied data and all 50 live MySQL CSVs against fresh Pandas results."""
from pathlib import Path
import csv
import json
import subprocess
import sys
import tempfile
import zipfile
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PYTHON = ROOT / "08_Python_Analysis"
SQL = ROOT / "06_SQL_Analysis" / "Banking_SQL_Analysis.sql"
INPUT = ROOT / "04_Excel_Power_Query" / "Banking_Power_Query.xlsx"
RESULTS = PYTHON / "SQL_Python_Results"
EXPECTED_COUNTS = {
    "_01_Bank": 15, "_02_Branch": 100, "_03_Customer": 5000,
    "_04_Account": 7500, "_05_Transaction": 25000, "_06_Loan": 3000,
    "_07_Loan_Payment": 12000, "_08_Deposit": 8000, "_09_Banking_Expense": 3000,
    "_10_Digital_Payment": 15000, "_11_Monthly_Financials": 1200,
}

def canonicalize(frame):
    frame.columns = frame.columns.str.lower()
    return frame.rename(columns={"status_pct": "account_pct"}) if "account_status" in frame else frame

def compare(path_a, path_b):
    a = canonicalize(pd.read_csv(path_a))
    b = canonicalize(pd.read_csv(path_b))
    assert set(a.columns) == set(b.columns), f"Column mismatch: {path_a.name}"
    a = a[b.columns]
    dimensions = [c for c in b.columns if a[c].dtype == "object" or b[c].dtype == "object"]
    keys = dimensions or list(b.columns)
    a = a.sort_values(keys, na_position="last").reset_index(drop=True)
    b = b.sort_values(keys, na_position="last").reset_index(drop=True)
    # MySQL outputs explicitly round SUM/AVG/percentages to two decimal places.
    pd.testing.assert_frame_equal(a, b, check_dtype=False, check_exact=False,
                                  atol=0.0050001, rtol=0)

def main():
    data = json.loads((PYTHON / "Banking_Python_PowerBI_Data.json").read_text(encoding="utf-8-sig"))
    counts = {name: len(table["rows"]) for name, table in data.items()}
    assert counts == EXPECTED_COUNTS and sum(counts.values()) == 79815
    for name, table in data.items():
        assert all(len(row) == len(table["columns"]) for row in table["rows"]), name
    print("PASS: 11 tables, 79,815 rows, consistent JSON row widths")
    paths = sorted(RESULTS.glob("BQ*.csv"))
    assert [p.name for p in paths] == [f"BQ{i:02}.csv" for i in range(1, 51)]
    for p in paths:
        with p.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
            assert len(rows) >= 2 and all(len(r) == len(rows[0]) for r in rows), p.name
    print("PASS: 50 nonempty, rectangular SQL result CSVs")
    reports = sorted((ROOT / "07_Power_BI_Dashboard").glob("*.pbix"))
    assert len(reports) == 3, "Expected three Power BI reports"
    for p in reports:
        with zipfile.ZipFile(p) as z:
            layout = json.loads(z.read("Report/Layout").decode("utf-16le"))
            assert len(layout["sections"]) == 6, p.name
    print("PASS: 3 Power BI packages, six report pages each (layout inspection)")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(PYTHON / "Banking_Python_Analysis.py"),
                        "--input", str(INPUT), "--output", tmp], check=True)
        for p in paths:
            compare(Path(tmp) / "Python_Results" / p.name, p)
    print("PASS: 50/50 SQL/Pandas results agree at SQL rounding precision")

if __name__ == "__main__":
    main()
