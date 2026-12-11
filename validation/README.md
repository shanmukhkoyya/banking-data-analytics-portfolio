# Reproducibility and validation

From the repository root:

```bash
python -m pip install -r 08_Python_Analysis/requirements.txt
python validation/validate_project.py
```

This check uses the prepared Excel workbook, supplied JSON, actual MySQL query CSVs and the three PBIX packages. It generates fresh Pandas results in a temporary directory, compares every query after normalizing column labels and sort order, and permits a 0.0050001 absolute numeric tolerance for SQL rounding to two decimal places. BQ18's equivalent percentage aliases are normalized explicitly.

The validator does not contact MySQL, does not expose credentials, and does not change the original project artifacts. PBIX checks inspect report layout metadata only; refresh and visual interaction require Power BI Desktop. The live MySQL execution was separately observed on 10 December 2026.

For the recorded local verification, see [validation evidence](RESULTS.md).
