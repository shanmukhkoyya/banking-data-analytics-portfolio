-- BANKING ANALYTICS PROJECT | MySQL 8 business analysis
-- Run after Banking_MySQL_Import.sql. All queries are read-only.
-- Amounts are INR unless explicitly marked crore; rates are percentage points.
-- Source data is synthetic; NULL values are retained. SUM and AVG ignore NULL.
-- Counts include all source rows unless a status or join condition is stated.
-- Ranked lists are sorted descending so tied leaders remain visible.
-- Digital payments and general transactions are analyzed separately to avoid double counting.

USE banking_analytics;

-- ===== BANK MASTER =====

-- BQ01: How many banks are available?
SELECT COUNT(*) AS total_banks FROM `_01_bank`;

-- BQ02: Which bank(s) have the highest branch count? Includes ties.
WITH branch_totals AS (
    SELECT b.Bank_ID, b.Bank_Name, COUNT(r.Branch_ID) AS branch_count
FROM `_01_bank` b LEFT JOIN `_02_branch` r ON b.Bank_ID = r.Bank_ID
GROUP BY b.Bank_ID, b.Bank_Name
)
SELECT * FROM branch_totals
WHERE branch_count = (SELECT MAX(branch_count) FROM branch_totals)
ORDER BY Bank_ID;

-- BQ03: Which bank(s) have the earliest incorporation year?
SELECT Bank_ID, Bank_Name, Incorporation_Year FROM `_01_bank`
WHERE Incorporation_Year = (SELECT MIN(Incorporation_Year) FROM `_01_bank`)
ORDER BY Bank_ID;

-- ===== BRANCH MASTER =====

-- BQ04: How many branches does each bank have?
SELECT b.Bank_ID, b.Bank_Name, COUNT(r.Branch_ID) AS branch_count
FROM `_01_bank` b LEFT JOIN `_02_branch` r ON b.Bank_ID = r.Bank_ID
GROUP BY b.Bank_ID, b.Bank_Name
ORDER BY branch_count DESC, b.Bank_ID;

-- BQ05: Which state has the highest branch count?
SELECT State, COUNT(*) AS branch_count
FROM `_02_branch`
GROUP BY State
ORDER BY branch_count DESC, State;

-- BQ06: Which cities have the most bank branches?
SELECT State, City, COUNT(*) AS branch_count FROM `_02_branch`
GROUP BY State, City ORDER BY branch_count DESC, State, City;

-- BQ07: How have branch openings changed over time?
SELECT YEAR(Opening_Date) AS reporting_year, COUNT(*) AS branches_opened
FROM `_02_branch`
GROUP BY YEAR(Opening_Date)
ORDER BY reporting_year;

-- ===== CUSTOMER =====

-- BQ08: What is the total number of customers?
SELECT COUNT(*) AS total_customers FROM `_03_customer`;

-- BQ09: What is the customer distribution by gender?
SELECT Gender, COUNT(*) AS customer_count
FROM `_03_customer`
GROUP BY Gender
ORDER BY customer_count DESC, Gender;

-- BQ10: Which customer segment has the most customers?
SELECT Customer_Segment, COUNT(*) AS customer_count
FROM `_03_customer`
GROUP BY Customer_Segment
ORDER BY customer_count DESC, Customer_Segment;

-- BQ11: What percentage of customers have verified KYC? Denominator: all customers.
SELECT COUNT(*) AS total_customers,
       SUM(CASE WHEN KYC_Status = 'Verified' THEN 1 ELSE 0 END) AS verified_customers,
       ROUND(100.0 * SUM(CASE WHEN KYC_Status = 'Verified' THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0), 2) AS verified_pct
FROM `_03_customer`;

-- BQ12: Which banking channel is most preferred?
SELECT Preferred_Channel, COUNT(*) AS customer_count
FROM `_03_customer`
GROUP BY Preferred_Channel
ORDER BY customer_count DESC, Preferred_Channel;

-- BQ13: How has onboarding changed over time?
SELECT YEAR(Onboarding_Date) AS reporting_year, COUNT(*) AS customers_onboarded
FROM `_03_customer`
GROUP BY YEAR(Onboarding_Date)
ORDER BY reporting_year;

-- ===== ACCOUNT =====

-- BQ14: What is the total number of accounts?
SELECT COUNT(*) AS total_accounts FROM `_04_account`;

-- BQ15: Which account type is most popular?
SELECT Account_Type, COUNT(*) AS account_count
FROM `_04_account`
GROUP BY Account_Type
ORDER BY account_count DESC, Account_Type;

-- BQ16: What is the total available balance across accounts?
SELECT ROUND(SUM(Available_Balance_INR), 2) AS total_balance_inr FROM `_04_account`;

-- BQ17: Which bank has the highest total account balance? Unmatched bank IDs remain visible.
SELECT a.Bank_ID, COALESCE(b.Bank_Name, 'Unmatched bank ID') AS bank_name,
       ROUND(SUM(a.Available_Balance_INR), 2) AS total_balance_inr
FROM `_04_account` a LEFT JOIN `_01_bank` b ON a.Bank_ID = b.Bank_ID
GROUP BY a.Bank_ID, b.Bank_Name
ORDER BY total_balance_inr DESC, a.Bank_ID;

-- BQ18: What percentage of accounts are in each status?
SELECT Account_Status, COUNT(*) AS account_count,
       ROUND(100.0 * COUNT(*) / NULLIF((SELECT COUNT(*) FROM `_04_account`), 0), 2) AS account_pct
FROM `_04_account` GROUP BY Account_Status ORDER BY account_count DESC, Account_Status;

-- ===== TRANSACTION =====

-- BQ19: What is the total number of transactions?
SELECT COUNT(*) AS total_transactions FROM `_05_transaction`;

-- BQ20: What is the value of successful transactions?
SELECT COUNT(*) AS successful_transactions, ROUND(SUM(Amount_INR), 2) AS successful_value_inr
FROM `_05_transaction` WHERE Transaction_Status = 'Success';

-- BQ21: Which transaction type is most frequently used?
SELECT Transaction_Type, COUNT(*) AS transaction_count
FROM `_05_transaction`
GROUP BY Transaction_Type
ORDER BY transaction_count DESC, Transaction_Type;

-- BQ22: Which transaction channel is most popular?
SELECT Channel, COUNT(*) AS transaction_count
FROM `_05_transaction`
GROUP BY Channel
ORDER BY transaction_count DESC, Channel;

-- BQ23: What is the transaction success and failure rate? Failed is the literal Failed status; all other statuses remain separate.
SELECT Transaction_Status, COUNT(*) AS transaction_count,
       ROUND(100.0 * COUNT(*) / NULLIF((SELECT COUNT(*) FROM `_05_transaction`), 0), 2) AS status_pct
FROM `_05_transaction` GROUP BY Transaction_Status ORDER BY transaction_count DESC, Transaction_Status;

-- BQ24: How do monthly transaction volumes and amounts change? Amount includes every status; successful value shown separately.
SELECT DATE_FORMAT(Transaction_Date, '%Y-%m') AS reporting_month,
       COUNT(*) AS transaction_count, ROUND(SUM(Amount_INR), 2) AS total_value_inr,
       ROUND(SUM(CASE WHEN Transaction_Status = 'Success' THEN Amount_INR ELSE 0 END), 2) AS successful_value_inr
FROM `_05_transaction`
GROUP BY DATE_FORMAT(Transaction_Date, '%Y-%m') ORDER BY reporting_month;

-- ===== LOAN =====

-- BQ25: What is the total number of loans?
SELECT COUNT(*) AS total_loans FROM `_06_loan`;

-- BQ26: What are the total sanctioned and disbursed loan amounts?
SELECT ROUND(SUM(Sanctioned_Amount_INR),2) AS sanctioned_inr,
       ROUND(SUM(Disbursed_Amount_INR),2) AS disbursed_inr FROM `_06_loan`;

-- BQ27: Which loan product has the highest demand?
SELECT Loan_Product, COUNT(*) AS loan_count
FROM `_06_loan`
GROUP BY Loan_Product
ORDER BY loan_count DESC, Loan_Product;

-- BQ28: What is the average interest rate by loan product?
SELECT Loan_Product, ROUND(AVG(Annual_Interest_Rate_Pct), 2) AS avg_interest_rate_pct
FROM `_06_loan` GROUP BY Loan_Product ORDER BY avg_interest_rate_pct DESC, Loan_Product;

-- BQ29: What is the distribution of loans by status?
SELECT Loan_Status, COUNT(*) AS loan_count
FROM `_06_loan`
GROUP BY Loan_Status
ORDER BY loan_count DESC, Loan_Status;

-- ===== LOAN PAYMENT =====

-- BQ30: What is the total loan repayment amount due?
SELECT ROUND(SUM(Due_Amount_INR), 2) AS total_due_inr FROM `_07_loan_payment`;

-- BQ31: What is the total amount paid by borrowers?
SELECT ROUND(SUM(Paid_Amount_INR), 2) AS total_paid_inr FROM `_07_loan_payment`;

-- BQ32: What is the loan repayment collection rate? Paid amount / due amount.
SELECT ROUND(100.0 * SUM(Paid_Amount_INR) / NULLIF(SUM(Due_Amount_INR), 0), 2) AS collection_rate_pct
FROM `_07_loan_payment`;

-- BQ33: How many payment records are overdue? Uses the Overdue payment status.
SELECT COUNT(*) AS overdue_payments FROM `_07_loan_payment` WHERE Payment_Status = 'Overdue';

-- BQ34: Which loan products have the highest average days past due? Matched loans and non-null days only.
SELECT l.Loan_Product, COUNT(p.Days_Past_Due) AS payment_records,
       ROUND(AVG(p.Days_Past_Due), 2) AS avg_days_past_due
FROM `_07_loan_payment` p INNER JOIN `_06_loan` l ON p.Loan_ID = l.Loan_ID
GROUP BY l.Loan_Product ORDER BY avg_days_past_due DESC, l.Loan_Product;

-- ===== DEPOSIT =====

-- BQ35: What is the total number of deposits?
SELECT COUNT(*) AS total_deposits FROM `_08_deposit`;

-- BQ36: What is the total deposit principal amount?
SELECT ROUND(SUM(Principal_Amount_INR), 2) AS total_principal_inr FROM `_08_deposit`;

-- BQ37: Which deposit product is most popular?
SELECT Deposit_Product, COUNT(*) AS deposit_count
FROM `_08_deposit`
GROUP BY Deposit_Product
ORDER BY deposit_count DESC, Deposit_Product;

-- BQ38: What is the average interest rate by deposit product?
SELECT Deposit_Product, ROUND(AVG(Annual_Rate_Pct), 2) AS avg_rate_pct
FROM `_08_deposit` GROUP BY Deposit_Product ORDER BY avg_rate_pct DESC, Deposit_Product;

-- ===== BANKING EXPENSE =====

-- BQ39: What is the total banking expense? All invoices regardless of approval status.
SELECT ROUND(SUM(Invoice_Amount_INR), 2) AS total_invoice_inr FROM `_09_banking_expense`;

-- BQ40: Which department has the highest expenses?
SELECT Department, ROUND(SUM(Invoice_Amount_INR), 2) AS total_invoice_inr
FROM `_09_banking_expense`
GROUP BY Department
ORDER BY total_invoice_inr DESC, Department;

-- BQ41: Which expense category contributes the most?
SELECT Expense_Category, ROUND(SUM(Invoice_Amount_INR), 2) AS total_invoice_inr
FROM `_09_banking_expense`
GROUP BY Expense_Category
ORDER BY total_invoice_inr DESC, Expense_Category;

-- BQ42: What is the distribution of expenses by approval status?
SELECT Approval_Status, COUNT(*) AS expense_count,
       ROUND(SUM(Invoice_Amount_INR),2) AS total_invoice_inr
FROM `_09_banking_expense` GROUP BY Approval_Status ORDER BY expense_count DESC, Approval_Status;

-- ===== DIGITAL PAYMENT =====

-- BQ43: What is the total number and value of digital payments? All recorded statuses.
SELECT COUNT(*) AS digital_payments, ROUND(SUM(Txn_Amount_INR),2) AS total_value_inr FROM `_10_digital_payment`;

-- BQ44: Which digital payment channel is most popular?
SELECT Payment_Channel, COUNT(*) AS payment_count
FROM `_10_digital_payment`
GROUP BY Payment_Channel
ORDER BY payment_count DESC, Payment_Channel;

-- BQ45: Which device type is most frequently used?
SELECT Device_Type, COUNT(*) AS payment_count
FROM `_10_digital_payment`
GROUP BY Device_Type
ORDER BY payment_count DESC, Device_Type;

-- BQ46: Which channel has the highest average response time?
SELECT Payment_Channel, ROUND(AVG(Response_Time_Seconds),2) AS avg_response_seconds
FROM `_10_digital_payment` GROUP BY Payment_Channel ORDER BY avg_response_seconds DESC, Payment_Channel;

-- ===== MONTHLY FINANCIALS =====

-- BQ47: What is the total banking income?
SELECT ROUND(SUM(Net_Interest_Income_INR_Crore + Other_Income_INR_Crore), 2) AS total_income_inr_crore FROM `_11_monthly_financials`;

-- BQ48: What are the total operating expenses?
SELECT ROUND(SUM(Operating_Expenses_INR_Crore), 2) AS total_operating_expenses_inr_crore FROM `_11_monthly_financials`;

-- BQ49: What is the total net profit?
SELECT ROUND(SUM(Net_Profit_INR_Crore), 2) AS total_net_profit_inr_crore FROM `_11_monthly_financials`;

-- BQ50: How do monthly income, expenses and net profit change?
SELECT DATE_FORMAT(Reporting_Month, '%Y-%m') AS reporting_month,
       ROUND(SUM(Net_Interest_Income_INR_Crore + Other_Income_INR_Crore), 2) AS income_inr_crore,
       ROUND(SUM(Operating_Expenses_INR_Crore), 2) AS expenses_inr_crore,
       ROUND(SUM(Net_Profit_INR_Crore), 2) AS net_profit_inr_crore
FROM `_11_monthly_financials` GROUP BY DATE_FORMAT(Reporting_Month, '%Y-%m') ORDER BY reporting_month;
