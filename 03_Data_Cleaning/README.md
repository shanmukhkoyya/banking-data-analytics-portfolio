# 03 · Data Cleaning | Treatment & Validation

**Banking Data Analytics Portfolio** · Koyya Shanmukh · Stage 3 of 10

[Portfolio home](../README.md) · [Previous: Data Profiling](../02_Data_Profiling/) · [Next: Power Query](../04_Excel_Power_Query/)

---

## Objective

Turn the profiling findings into documented treatment decisions while preserving business meaning.

## Deliverables

| File | Purpose |
|---|---|
| [Cleaned workbook](Banking_Cleaned_Workbook.xlsx) | Manually prepared dataset and review evidence |
| [Data cleaning report](Banking_Data_Cleaning_Report.pdf) | Treatment log, methodology and final validation |

## Treatment policy

| Issue | Treatment |
|---|---|
| Confirmed duplicate IDs | Keep one record per business key. |
| Missing categories | Use explicit Unknown / Not Recorded labels where appropriate. |
| Missing personal details and dates | Retain missing values rather than inventing information. |
| Selected numerical gaps | Apply documented group mean/median estimates. |
| Currency stored as text | Standardize and convert to numeric values. |
| Unmatched references and unusual financial amounts | Flag for review; do not silently discard. |

## Selected outcomes

- 15 banks and 100 branches after cleaning.
- 5,000 customers, with 60 missing birth dates and 60 missing email values retained.
- 7,500 accounts; 67 balance estimates and 67 interest-rate estimates documented.
- 25,000 transactions; unusual negative amounts and invalid references retained for review.

## Validation and handoff

Recheck primary IDs, blanks, saved cell values and selected business rules. Use the workbook's cleaning summary and exceptions as an audit trail. Manual cleaning and the later Power Query workflow have different documented treatments; do not assume their blank counts are identical.

**Skills demonstrated:** Excel cleaning, business-rule application, imputation, data standardization and exception handling.

---

[Portfolio home](../README.md) · [Previous: Data Profiling](../02_Data_Profiling/) · [Next: Power Query](../04_Excel_Power_Query/)
