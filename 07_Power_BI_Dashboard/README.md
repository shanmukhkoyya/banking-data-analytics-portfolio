# Power BI and DAX
Three six-page reports use the same banking model and 24 custom DAX measures. Each connects to a different source.
| Report | Source |
|---|---|
| [Excel](Banking_Analytics_Dashboard.pbix) | Prepared Excel workbook |
| [MySQL](Banking_Analytics_Dashboard_SQL.pbix) | Local banking_analytics database |
| [Python](Banking_Analytics_Dashboard_Python_Setup.pbix) | Python-generated JSON |

Open in Power BI Desktop. Update source settings or the PythonDataFile parameter for your environment before refreshing. No credentials are provided in this repository.

## Report page guide

| Page | Business focus |
|---|---|
| Banking Overview | Bank and branch coverage, customer segments, account status |
| Customers & Accounts | Customer demographics and account performance |
| Transactions & Digital | Transaction reliability and digital payment channels |
| Loans & Repayments | Loan products and collection performance |
| Deposits & Expenses | Deposit portfolio and operating expenditure |
| Monthly Financials | Income, expense and profit trends |

The three source-specific reports are alternative implementations of the same analysis, not three unrelated dashboards. Start with the Excel-source report for a workbook-based demonstration.

[Model data dictionary](../10_Project_Documentation/DATA_DICTIONARY.md) · [KPI definitions](../10_Project_Documentation/KPI_DEFINITIONS.md) · [Validation evidence](../validation/RESULTS.md)
