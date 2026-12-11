# Dataset and data dictionary

All tables are synthetic. The prepared source contains **79,815 rows across 11 tables**. Each table’s first column is its business record identifier. Unknown values and unmatched keys are intentionally retained when documented.

## Table inventory

| Table | Rows | Intended grain | Record ID |
|---|---:|---|---|
| `_01_Bank` | 15 | Bank master and categories | `Bank_ID` |
| `_02_Branch` | 100 | Branch network and geographic footprint | `Branch_ID` |
| `_03_Customer` | 5,000 | Customer demographics, KYC and segments | `Customer_ID` |
| `_04_Account` | 7,500 | Account portfolio and balances | `Account_ID` |
| `_05_Transaction` | 25,000 | Transaction activity and status | `Transaction_ID` |
| `_06_Loan` | 3,000 | Loan portfolio and lending terms | `Loan_ID` |
| `_07_Loan_Payment` | 12,000 | Loan repayment records | `Payment_ID` |
| `_08_Deposit` | 8,000 | Deposit portfolio | `Deposit_ID` |
| `_09_Banking_Expense` | 3,000 | Department expenses | `Expense_ID` |
| `_10_Digital_Payment` | 15,000 | Digital transaction activity | `Digital_Txn_ID` |
| `_11_Monthly_Financials` | 1,200 | Monthly bank financial reporting | `Financial_Record_ID` |

## Fields by table

### _01_Bank

`Bank_ID`, `Bank_Name`, `Bank_Category`, `Head_Office_State`, `Incorporation_Year`, `Reporting_Currency`, `Peer_Group`, `Record_Status`

### _02_Branch

`Branch_ID`, `Bank_ID`, `Branch_Name`, `State`, `City`, `Branch_Type`, `Opening_Date`, `Employee_Count`, `Monthly_Rent_INR`, `IFSC_Code`

### _03_Customer

`Customer_ID`, `Customer_Name`, `Date_of_Birth`, `Gender`, `Mobile_Number`, `Email_Address`, `State`, `City`, `Customer_Segment`, `KYC_Status`, `Onboarding_Date`, `Preferred_Channel`

### _04_Account

`Account_ID`, `Customer_ID`, `Bank_ID`, `Branch_ID`, `Account_Type`, `Account_Open_Date`, `Account_Status`, `Available_Balance_INR`, `Nominee_Registered`, `Interest_Rate_Pct`

### _05_Transaction

`Transaction_ID`, `Account_ID`, `Transaction_Date`, `Transaction_Time`, `Transaction_Type`, `Channel`, `Direction`, `Amount_INR`, `Transaction_Status`, `Merchant_or_Counterparty`, `Reference_Code`

### _06_Loan

`Loan_ID`, `Customer_ID`, `Bank_ID`, `Branch_ID`, `Loan_Product`, `Sanctioned_Amount_INR`, `Disbursed_Amount_INR`, `Annual_Interest_Rate_Pct`, `Tenure_Months`, `Disbursement_Date`, `Maturity_Date`, `Loan_Status`, `Collateral_Type`

### _07_Loan_Payment

`Payment_ID`, `Loan_ID`, `Due_Date`, `Payment_Date`, `Due_Amount_INR`, `Paid_Amount_INR`, `Payment_Mode`, `Payment_Status`, `Days_Past_Due`

### _08_Deposit

`Deposit_ID`, `Account_ID`, `Customer_ID`, `Bank_ID`, `Deposit_Product`, `Start_Date`, `Maturity_Date`, `Principal_Amount_INR`, `Annual_Rate_Pct`, `Deposit_Status`

### _09_Banking_Expense

`Expense_ID`, `Bank_ID`, `Branch_ID`, `Expense_Date`, `Financial_Year`, `Department`, `Expense_Category`, `Vendor_Name`, `Invoice_Amount_INR`, `Approval_Status`

### _10_Digital_Payment

`Digital_Txn_ID`, `Account_ID`, `Customer_ID`, `Bank_ID`, `Txn_Date`, `Payment_Channel`, `Txn_Amount_INR`, `Txn_Status`, `Device_Type`, `Beneficiary_Type`, `Response_Time_Seconds`

### _11_Monthly_Financials

`Financial_Record_ID`, `Bank_ID`, `Reporting_Month`, `Total_Deposits_INR_Crore`, `Total_Advances_INR_Crore`, `Net_Interest_Income_INR_Crore`, `Other_Income_INR_Crore`, `Operating_Expenses_INR_Crore`, `Provisions_INR_Crore`, `Net_Profit_INR_Crore`, `Gross_NPA_Pct`, `Net_NPA_Pct`, `Capital_Adequacy_Pct`, `CASA_Pct`

## Units and conventions

- INR fields are rupees unless explicitly suffixed `_Crore` (1 crore = 10,000,000 INR).
- Percentage fields are percentage points, not fractions.
- General transactions and digital payments are separate populations; do not sum counts as unique transactions.
- Dates cover multiple years; a monthly financial record is one bank/month, not a single transaction.
- Direct names, emails and phone numbers are synthetic illustrative fields; do not contact them.
