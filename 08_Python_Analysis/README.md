# 08 · Python | Analysis & MySQL Integration

**Banking Data Analytics Portfolio** · Koyya Shanmukh · Stage 8 of 10

[Portfolio home](../README.md) · [Previous: Power BI](../07_Power_BI_Dashboard/) · [Next: Final Report](../09_Final_Report/)

---

## Objective

Use Python to independently calculate business metrics, automate MySQL query execution, create visuals and supply data for Power BI.

## Deliverables

| File | Purpose |
|---|---|
| [Pandas analysis](Banking_Python_Analysis.py) | 50 analytical answers and generated outputs |
| [MySQL integration](Banking_SQL_Python_Analysis.py) | Executes 50 SQL questions against a local database |
| [Python Power BI JSON](Banking_Python_PowerBI_Data.json) | Prepared data source for Power BI |
| [Requirements](requirements.txt) | Python dependencies |
| [SQL results](SQL_Python_Results/) | 50 actual MySQL CSVs and dashboard |
| [Local validation dashboard](Banking_SQL_Python_Dashboard_Local_Validation.webp) | Earlier reference visualization |

## Live MySQL dashboard

![Banking MySQL and Python dashboard](SQL_Python_Results/Banking_SQL_Python_Dashboard.webp)

## Independently generated Pandas dashboard

![Pandas dashboard](../assets/Banking_Pandas_Dashboard.png)

## Run locally

Run from this folder, with the numbered project directories preserved.

```bash
python -m pip install -r requirements.txt
python Banking_Python_Analysis.py
python Banking_SQL_Python_Analysis.py --user python_user
```

The MySQL script requires a running local database and a read-only user with access. Enter the password at the prompt; it is not displayed by default. Do not save it in the code.

## Validation

All 50 live MySQL queries completed on 10 December 2026. Fresh Pandas outputs were then compared against those 50 CSVs, with equivalent labels normalized and a documented two-decimal rounding tolerance. **50/50 matched.** Run the [validation guide](../validation/README.md) to reproduce the cross-check.

**Skills demonstrated:** Pandas, Matplotlib, MySQL Connector, CSV/JSON export, Python automation and reconciliation.

---

[Portfolio home](../README.md) · [Previous: Power BI](../07_Power_BI_Dashboard/) · [Next: Final Report](../09_Final_Report/)
