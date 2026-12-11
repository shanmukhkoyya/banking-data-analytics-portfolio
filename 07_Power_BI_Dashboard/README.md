# 07 · Power BI | Interactive Reporting

**Banking Data Analytics Portfolio** · Koyya Shanmukh · Stage 7 of 10

[Portfolio home](../README.md) · [Previous: MySQL](../06_SQL_Analysis/) · [Next: Python](../08_Python_Analysis/)

---

## Objective

Translate the analytical model into six interactive reporting pages, allowing decision-makers to explore different areas of the banking business.

## Report versions

| Download | Source | Best use |
|---|---|---|
| [Excel-source dashboard](Banking_Analytics_Dashboard.pbix) | Prepared Excel workbook | First demonstration without a database |
| [MySQL-source dashboard](Banking_Analytics_Dashboard_SQL.pbix) | Local MySQL database | Database-backed reporting |
| [Python-source dashboard](Banking_Analytics_Dashboard_Python_Setup.pbix) | Python-generated JSON | Demonstrates Python-to-Power BI integration |

Each version uses the same six report pages, 24 custom DAX measures and 18 model relationships, rather than representing three separate analyses.

## Report page guide

| Page | Business focus |
|---|---|
| Banking Overview | Banks, branches, customer segments and account status |
| Customers & Accounts | Customer and account performance |
| Transactions & Digital | Transaction reliability and digital payment channels |
| Loans & Repayments | Lending and payment collection |
| Deposits & Expenses | Deposit portfolio and spending |
| Monthly Financials | Income, expense and profitability trends |

## Open and refresh

1. Open a PBIX file in Power BI Desktop.
2. Update the appropriate source setting: Excel workbook path, MySQL server/database, or PythonDataFile JSON path.
3. Refresh and check 15 banks, 100 branches, 5,000 customers and 7,500 accounts.
4. Explore page visuals, filters and measures. Do not publish credentials.

The Python-source report was refreshed and saved on 10 December. The repository validator checks all three report layouts (six pages each), not every live visual interaction or refresh.

[Data dictionary](../10_Project_Documentation/DATA_DICTIONARY.md) · [KPI definitions](../10_Project_Documentation/KPI_DEFINITIONS.md)

**Skills demonstrated:** Power BI, DAX, semantic modeling, data-source migration and dashboard storytelling.

---

[Portfolio home](../README.md) · [Previous: MySQL](../06_SQL_Analysis/) · [Next: Python](../08_Python_Analysis/)
