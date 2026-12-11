# 04 · Power Query | Repeatable Data Preparation

**Banking Data Analytics Portfolio** · Koyya Shanmukh · Stage 4 of 10

[Portfolio home](../README.md) · [Previous: Data Cleaning](../03_Data_Cleaning/) · [Next: Excel Analysis](../05_Excel_Analysis/)

---

## Objective

Build a repeatable preparation workflow in Excel Power Query instead of relying only on one-time manual edits.

## Deliverables

- [Power Query workbook](Banking_Power_Query.xlsx) — prepared tables and applied steps.
- [Transformation report](Banking_Power_Query_Transformation_Report.pdf) — full before/after evidence.

## Process

1. Import all 11 source tables.
2. Profile full columns and remove duplicate business IDs.
3. Standardize text, numeric values, dates and categories.
4. Treat selected missing values using documented rules.
5. Load each query to a worksheet and reconcile the saved output.

## Reconciliation

| Quality metric | Raw | Prepared |
|---|---:|---:|
| Records | 80,074 | 79,815 |
| Blank cells | 2,598 | 1,183 |
| Duplicate ID occurrences removed | — | 259 |

All 11 prepared tables have unique primary IDs and zero saved Excel cell errors. Selected reference checks flag 48 unmatched rows across six tables. Remaining blanks, unusual financial amounts and NPA exceptions are documented rather than hidden.

## Reproduce

Open the workbook in Excel, select **Data → Queries & Connections**, inspect Applied Steps, and update the source workbook path if necessary. Refresh in a local copy and compare row counts with the report. The saved output is the source for later analyses; the report does not independently certify a fresh refresh.

**Skills demonstrated:** Power Query ETL, type conversion, repeatable transformation and reconciliation.

---

[Portfolio home](../README.md) · [Previous: Data Cleaning](../03_Data_Cleaning/) · [Next: Excel Analysis](../05_Excel_Analysis/)
