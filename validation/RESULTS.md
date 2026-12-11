# Validation evidence — 11 December 2026

| Check | Outcome |
|---|---|
| Prepared JSON tables and record counts | PASS — 11 tables, 79,815 rows |
| JSON row widths | PASS — consistent across all tables |
| MySQL query output files | PASS — 50 nonempty, rectangular CSV files |
| Power BI report layout | PASS — three packages, six pages each |
| SQL vs independently regenerated Pandas outputs | PASS — 50/50 business questions |

The MySQL outputs were generated using the project's live local database on 10 December 2026. The validation reruns the Pandas analysis from the prepared Excel workbook and reconciles each saved MySQL result. Equivalent column names and row ordering are normalized; numeric values are compared at SQL two-decimal rounding precision (absolute tolerance 0.0050001).

This is a repeatable local check, not a claim of production data accuracy, an active online database, or an automated Power BI refresh test.

[Reproduce these checks](README.md) · [Browse the 50 results](../10_Project_Documentation/QUERY_INDEX.md)
