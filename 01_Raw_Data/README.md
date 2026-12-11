# 01 · Raw Data | Source Dataset

**Banking Data Analytics Portfolio** · Koyya Shanmukh · Stage 1 of 10

[Portfolio home](../README.md) · [Next: Data Profiling](../02_Data_Profiling/)

---

## Business purpose

The fictional Bharat Banking Group needs a consistent view of customers, accounts, transactions, lending and profitability. This stage preserves the input dataset, including deliberately introduced quality issues, so each subsequent cleaning decision can be explained and audited.

## Deliverable

| File | Role |
|---|---|
| [Banking_Raw_Data_Workbook.xlsx](Banking_Raw_Data_Workbook.xlsx) | Reconstructed synthetic source workbook; baseline for profiling and Power Query |

## Dataset inventory

| Subject area | Raw records | Prepared records |
|---|---:|---:|
| Bank | 16 | 15 |
| Branch | 100 | 100 |
| Customer | 5,020 | 5,000 |
| Account | 7,530 | 7,500 |
| Transaction | 25,100 | 25,000 |
| Loan | 3,000 | 3,000 |
| Loan payment | 12,048 | 12,000 |
| Deposit | 8,000 | 8,000 |
| Banking expense | 3,000 | 3,000 |
| Digital payment | 15,060 | 15,000 |
| Monthly financials | 1,200 | 1,200 |
| **Total** | **80,074** | **79,815** |

Counts come from the [Power Query reconciliation report](../04_Excel_Power_Query/Banking_Power_Query_Transformation_Report.pdf).

## How to explore

1. Download the workbook and open in Excel.
2. Inspect sheet headers, field types, identifiers and a sample of records.
3. Use the [data dictionary](../10_Project_Documentation/DATA_DICTIONARY.md) for the prepared table structure.
4. Compare issues against the next stage's quality assessment.

**Data care:** This is synthetic, reconstructed data for portfolio learning, not real bank records. Do not contact any illustrative people or use these values for actual financial decisions. Keep the original workbook unchanged.

**Skills demonstrated:** data inventory, business understanding, source preservation and relational grain.

---

[Portfolio home](../README.md) · [Next: Data Profiling](../02_Data_Profiling/)
