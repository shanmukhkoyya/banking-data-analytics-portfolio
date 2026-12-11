# 02 · Data Profiling | Quality Assessment

**Banking Data Analytics Portfolio** · Koyya Shanmukh · Stage 2 of 10

[Portfolio home](../README.md) · [Previous: Raw Data](../01_Raw_Data/) · [Next: Data Cleaning](../03_Data_Cleaning/)

---

## Objective

Profile all 11 source worksheets before changing any records. The assessment separates confirmed defects from potential issues that require business-rule review.

## Deliverable

[Open the Banking Data Quality Assessment (PDF)](Banking_Data_Quality_Assessment.pdf)

## Quality framework

| Check | Why it matters |
|---|---|
| Missing values | Identify incomplete fields and determine whether blanks are legitimate. |
| Duplicate records | Prevent inflated counts and duplicated financial totals. |
| Inconsistent text / extra spaces | Ensure equivalent categories group together. |
| Date issues | Avoid misleading time-series and duration calculations. |
| Incorrect types | Ensure amounts and dates can be calculated correctly. |
| Invalid values | Flag implausible values and malformed identifiers. |
| Outliers | Investigate unusual observations using IQR without assuming error. |

## Examples from the assessment

- Bank master: duplicate BBG006.
- Branch master: three missing and two malformed IFSC codes.
- Customer: 20 duplicate customer IDs; missing birth dates, emails, cities and KYC statuses.
- Account and transaction data: inconsistencies in categories and currency-formatted values require treatment.

## Review strategy

Inspect each sheet using the same quality categories. Record observations, distinguish a statistical flag from a data error, then defer treatment to the cleaning stage. The assessment is an initial audit, not proof all business rules hold.

**Skills demonstrated:** data profiling, duplicate detection, missingness analysis, IQR interpretation and quality documentation.

---

[Portfolio home](../README.md) · [Previous: Raw Data](../01_Raw_Data/) · [Next: Data Cleaning](../03_Data_Cleaning/)
