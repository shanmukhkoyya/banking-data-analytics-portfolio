# 06 · MySQL | Relational Analysis

**Banking Data Analytics Portfolio** · Koyya Shanmukh · Stage 6 of 10

[Portfolio home](../README.md) · [Previous: Excel Analysis](../05_Excel_Analysis/) · [Next: Power BI](../07_Power_BI_Dashboard/)

---

## Objective

Implement a relational database and convert the business requirements into 50 repeatable analytical SQL queries.

## Deliverables

| File | Purpose |
|---|---|
| [MySQL import](Banking_MySQL_Import.sql) | Creates the banking_analytics database and imports 11 tables |
| [SQL analysis](Banking_SQL_Analysis.sql) | 50 read-only business queries |
| [SQL analysis report](Banking_SQL_Analysis_Report.pdf) | Database structure, findings and verification approach |
| [Question index](../10_Project_Documentation/QUERY_INDEX.md) | All 50 questions with actual CSV outputs |

## Database and analysis

MySQL / InnoDB, 79,815 prepared records, one primary key per table. Foreign keys are intentionally omitted from the import so documented unmatched references remain available for review. SQL uses aggregation, grouping, joins, conditional logic, dates and business-specific calculations.

## Example results

| KPI | Result |
|---|---:|
| Customers | 5,000 |
| Successful transactions | 23,492 |
| Successful transaction value | INR 2,917,713,224.41 |
| Total banking income | INR 35,789.94 crore |

## Run locally

1. Connect to a local MySQL server in Workbench.
2. Execute the import script **only on a fresh database**; it creates `banking_analytics`.
3. Run the analysis script and inspect its results.
4. For a separate read-only user with SELECT access, run the Python integration in [stage 08](../08_Python_Analysis/).

The earlier SQL report used SQL-equivalent local validation. The later 10 December live MySQL run completed all 50 queries, and the 11 December reconciliation independently matched all 50 outputs with Pandas.

**Skills demonstrated:** relational modeling, SQL queries, database import, business metrics and independent reconciliation.

---

[Portfolio home](../README.md) · [Previous: Excel Analysis](../05_Excel_Analysis/) · [Next: Power BI](../07_Power_BI_Dashboard/)
