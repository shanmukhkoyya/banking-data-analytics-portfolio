# Python analysis and SQL integration

The Pandas script produces 50 business answers and the JSON data source for Power BI. The MySQL script runs the same 50 business queries directly against the local database, exporting CSVs and a six-panel dashboard.

```bash
python -m pip install -r requirements.txt
python Banking_Python_Analysis.py
python Banking_SQL_Python_Analysis.py --user python_user
```

Run from this folder after the MySQL database is imported. Enter credentials locally at the prompt.

- [Python Power BI JSON](Banking_Python_PowerBI_Data.json)
- [All 50 live MySQL results](SQL_Python_Results/)
- [Local SQL-validation dashboard](Banking_SQL_Python_Dashboard_Local_Validation.webp)

## Live MySQL dashboard

![MySQL Python dashboard](SQL_Python_Results/Banking_SQL_Python_Dashboard.webp)

## Independent Pandas analysis

![Pandas-generated dashboard](../assets/Banking_Pandas_Dashboard.png)

[Validation results](../validation/RESULTS.md) · [Reproduce the SQL/Pandas reconciliation](../validation/README.md)
