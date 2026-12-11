![Banking Analytics — end-to-end data analytics portfolio](assets/portfolio-banner.svg)

# Banking Data Analytics Portfolio | End-to-End Case Study

**Portfolio project by Koyya Shanmukh**  
Excel · Power Query · MySQL · Python (Pandas, Matplotlib) · Power BI · DAX

**Business problem:** How can a banking management team monitor customer coverage, transaction reliability, lending performance, digital adoption and profitability using one consistent analytical dataset?

This case study builds an end-to-end solution from raw banking records through data quality checks, SQL and Python analysis, and interactive Power BI reporting.

**Start here:** [Executive report](09_Final_Report/Banking_Final_Project_Report.pdf) · [Power BI dashboards](07_Power_BI_Dashboard/) · [50 business questions and results](10_Project_Documentation/QUERY_INDEX.md) · [Validation evidence](validation/RESULTS.md)

## Project at a glance

| Dataset | Analytics | Reporting |
|---|---|---|
| 11 source tables · 79,815 prepared records | 50 SQL and Pandas business questions | 49 Excel PivotTables · 31 charts |
| 15 banks · 100 branches | 5,000 customers · 7,500 accounts | 3 Power BI reports · 6 pages each · 24 custom DAX measures |

## Dashboard preview | MySQL + Python

![Six-panel banking analytics dashboard generated from live MySQL query results](08_Python_Analysis/SQL_Python_Results/Banking_SQL_Python_Dashboard.webp)

The 50 SQL queries were executed successfully through Python against MySQL on 10 December 2026. The dashboard visualizes customer segments, transaction statuses, loan products, expenses, digital payments and monthly financials.

[View the independently generated Pandas dashboard](assets/Banking_Pandas_Dashboard.png).

## Key findings and recommendations

| KPI | Result | Business interpretation |
|---|---:|---|
| Verified KYC | 82.78% (4,139 of 5,000) | Follow up on the 861 customers without verified KYC |
| Active accounts | 86.80% (6,510 of 7,500) | Investigate inactive account segments |
| Successful transactions | 93.97% (23,492 of 25,000) | Monitor failure, reversal and pending statuses by channel |
| Repayment collection | 91.97% | Investigate 1,492 overdue payment records by product |
| Total income | INR 35,789.94 crore | Compare monthly income, expense and net profit trends |
| Net profit | INR 15,702.62 crore | Track profitability alongside expense approvals |

These findings describe a fictional banking dataset; they are not real banking performance or financial advice.

## Project architecture

```mermaid
flowchart TD
    A[Raw banking workbook] --> B[Data profiling and quality audit]
    B --> C[Documented data cleaning]
    C --> D[Excel Power Query transformations]
    D --> E[Excel PivotTables and charts]
    D --> F[MySQL database and 50 SQL queries]
    D --> G[Python Pandas and visualization]
    F --> H[Live MySQL Python query results]
    D --> I[Excel-source Power BI]
    F --> J[MySQL-source Power BI]
    G --> K[Python-source Power BI]
    E --> L[Business insights and final report]
    H --> L
    I --> L
    J --> L
    K --> L
```

## Verified analytical results

| Check | Result |
|---|---|
| Prepared JSON schema and counts | 11 tables, 79,815 records |
| Live MySQL result exports | 50/50 CSVs present and structurally valid |
| SQL vs fresh Pandas outputs | **50/50 agree**, at documented SQL rounding precision |
| Power BI packages | 3 reports, 6 pages each (layout checked) |

[Run the validation](validation/) · [Data dictionary](10_Project_Documentation/DATA_DICTIONARY.md) · [KPI definitions](10_Project_Documentation/KPI_DEFINITIONS.md)

## Explore the project

| Stage | Main deliverables |
|---|---|
| [01 Raw data](01_Raw_Data/) | [Original workbook](01_Raw_Data/Banking_Raw_Data_Workbook.xlsx) |
| [02 Data profiling](02_Data_Profiling/) | [Quality assessment](02_Data_Profiling/Banking_Data_Quality_Assessment.pdf) |
| [03 Data cleaning](03_Data_Cleaning/) | [Cleaned workbook](03_Data_Cleaning/Banking_Cleaned_Workbook.xlsx) · [Cleaning report](03_Data_Cleaning/Banking_Data_Cleaning_Report.pdf) |
| [04 Power Query](04_Excel_Power_Query/) | [Transformed workbook](04_Excel_Power_Query/Banking_Power_Query.xlsx) · [Transformation report](04_Excel_Power_Query/Banking_Power_Query_Transformation_Report.pdf) |
| [05 Excel analysis](05_Excel_Analysis/) | [PivotTables and charts](05_Excel_Analysis/Banking_Excel_Analysis.xlsx) |
| [06 SQL analysis](06_SQL_Analysis/) | [MySQL import](06_SQL_Analysis/Banking_MySQL_Import.sql) · [50 queries](06_SQL_Analysis/Banking_SQL_Analysis.sql) · [Analysis report](06_SQL_Analysis/Banking_SQL_Analysis_Report.pdf) |
| [07 Power BI](07_Power_BI_Dashboard/) | Three PBIX reports: Excel, MySQL and Python |
| [08 Python analysis](08_Python_Analysis/) | [Pandas script](08_Python_Analysis/Banking_Python_Analysis.py) · [MySQL script](08_Python_Analysis/Banking_SQL_Python_Analysis.py) · [50 CSV outputs](08_Python_Analysis/SQL_Python_Results/) |
| [09 Final report](09_Final_Report/) | [Executive summary, findings and recommendations](09_Final_Report/Banking_Final_Project_Report.pdf) |
| [10 Documentation](10_Project_Documentation/) | [Case study](10_Project_Documentation/Banking_Analytics_Project_Case_Study.pdf) · [Business questions](10_Project_Documentation/Banking_Business_Questions.pdf) · [Business rules](10_Project_Documentation/Banking_Business_Rule_Review.xlsx) |

## Reproduce the analysis

1. Download the repository, preserving the numbered folders. Open the Excel analysis workbook. Excel/Power Query source paths may need updating on another computer.
2. In MySQL Workbench, run `Banking_MySQL_Import.sql` **only on a fresh installation** (it creates the `banking_analytics` database). Then execute `Banking_SQL_Analysis.sql`.
3. From the project root:

```bash
cd 08_Python_Analysis
python -m pip install -r requirements.txt
python Banking_Python_Analysis.py
python Banking_SQL_Python_Analysis.py --user python_user
```

Use a local MySQL read-only account with access to the project database. Enter its password at the prompt; no password is stored in the script.

4. Open the Power BI reports in Power BI Desktop. Update the Excel file path, MySQL server credentials or PythonDataFile JSON path as appropriate. Refresh to verify the main totals.

## Skills demonstrated

- Data profiling, cleaning, transformation and business-rule validation
- Relational data modeling, SQL business analysis and MySQL connectivity
- Pandas analysis, Matplotlib visualization and cross-tool reconciliation
- Power BI semantic modeling, DAX measures and multi-page dashboard design
- Business storytelling, actionable recommendations and reproducible documentation

## Data quality and limitations

Missing information, unusual amounts and unmatched reference keys were documented rather than fabricated. The data is synthetic; names, phone numbers and email addresses are illustrative and must not be used to contact people. The files reflect the locally verified project, not a live production banking system.

**Author:** Koyya Shanmukh  
**Project completed:** December 2026
