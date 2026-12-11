"""Banking Analytics | Pandas EDA, 50 business questions and Power BI exports.

Run: python Banking_Python_Analysis.py --input ../04_Excel_Power_Query/Banking_Power_Query.xlsx
Optional: --output path/to/08_Python_Analysis
"""
from pathlib import Path
import argparse
import csv
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

def frequency(frame, column, name):
    return frame.groupby(column, dropna=False).size().rename(name).reset_index().sort_values(
        [name, column], ascending=[False, True], na_position="last"
    )

def sum_by(frame, column, value, name):
    return frame.groupby(column, dropna=False)[value].sum(min_count=1).rename(name).reset_index().sort_values(
        [name, column], ascending=[False, True]
    )

def scalar(**values):
    return pd.DataFrame([values])

def safe_ratio(numerator, denominator):
    return 100 * numerator / denominator if denominator else float("nan")

def yearly(frame, date, name):
    return frame.assign(reporting_year=pd.to_datetime(frame[date]).dt.year.astype("Int64")).groupby(
        "reporting_year", dropna=False).size().rename(name).reset_index()

def status_mix(frame, col, name):
    result = frequency(frame, col, name)
    result["status_pct"] = 100 * result[name] / len(frame) if len(frame) else float("nan")
    return result

def analyze(tables):
    bank, branch, customer, account, txn, loan, payment, deposit, expense, digital, fin = [
        tables[name] for name in sorted(tables)
    ]
    results = {}
    branches = bank[["Bank_ID", "Bank_Name"]].merge(
        branch.groupby("Bank_ID").size().rename("branch_count"), on="Bank_ID", how="left"
    ).fillna({"branch_count": 0})
    branches = branches.sort_values(["branch_count", "Bank_ID"], ascending=[False, True])
    results[1] = scalar(total_banks=len(bank))
    results[2] = branches[branches.branch_count == branches.branch_count.max()]
    results[3] = bank.loc[bank.Incorporation_Year == bank.Incorporation_Year.min(),
                          ["Bank_ID", "Bank_Name", "Incorporation_Year"]]
    results[4] = branches
    results[5] = frequency(branch, "State", "branch_count")
    results[6] = branch.groupby(["State", "City"], dropna=False).size().rename("branch_count").reset_index().sort_values(
        ["branch_count", "State", "City"], ascending=[False, True, True])
    results[7] = yearly(branch, "Opening_Date", "branches_opened")
    results[8] = scalar(total_customers=len(customer))
    results[9] = frequency(customer, "Gender", "customer_count")
    results[10] = frequency(customer, "Customer_Segment", "customer_count")
    verified = customer.KYC_Status.eq("Verified").sum()
    results[11] = scalar(total_customers=len(customer), verified_customers=verified,
                         verified_pct=safe_ratio(verified, len(customer)))
    results[12] = frequency(customer, "Preferred_Channel", "customer_count")
    results[13] = yearly(customer, "Onboarding_Date", "customers_onboarded")
    results[14] = scalar(total_accounts=len(account))
    results[15] = frequency(account, "Account_Type", "account_count")
    results[16] = scalar(total_balance_inr=account.Available_Balance_INR.sum(min_count=1))
    balances = sum_by(account, "Bank_ID", "Available_Balance_INR", "total_balance_inr").merge(
        bank[["Bank_ID", "Bank_Name"]], on="Bank_ID", how="left")
    balances["Bank_Name"] = balances.Bank_Name.fillna("Unmatched bank ID")
    results[17] = balances
    results[18] = status_mix(account, "Account_Status", "account_count")
    results[19] = scalar(total_transactions=len(txn))
    successful = txn[txn.Transaction_Status.eq("Success")]
    results[20] = scalar(successful_transactions=len(successful),
                         successful_value_inr=successful.Amount_INR.sum(min_count=1))
    results[21] = frequency(txn, "Transaction_Type", "transaction_count")
    results[22] = frequency(txn, "Channel", "transaction_count")
    results[23] = status_mix(txn, "Transaction_Status", "transaction_count")
    monthly = txn.assign(reporting_month=pd.to_datetime(txn.Transaction_Date).dt.to_period("M").astype(str),
                         successful_value=txn.Amount_INR.where(txn.Transaction_Status.eq("Success"), 0))
    results[24] = monthly.groupby("reporting_month", dropna=False).agg(
        transaction_count=("Transaction_ID", "size"), total_value_inr=("Amount_INR", "sum"),
        successful_value_inr=("successful_value", "sum")).reset_index()
    results[25] = scalar(total_loans=len(loan))
    results[26] = scalar(sanctioned_inr=loan.Sanctioned_Amount_INR.sum(min_count=1),
                         disbursed_inr=loan.Disbursed_Amount_INR.sum(min_count=1))
    results[27] = frequency(loan, "Loan_Product", "loan_count")
    results[28] = loan.groupby("Loan_Product", dropna=False).Annual_Interest_Rate_Pct.mean().rename(
        "avg_interest_rate_pct").reset_index().sort_values("avg_interest_rate_pct", ascending=False)
    results[29] = frequency(loan, "Loan_Status", "loan_count")
    due = payment.Due_Amount_INR.sum(min_count=1)
    paid = payment.Paid_Amount_INR.sum(min_count=1)
    results[30] = scalar(total_due_inr=due)
    results[31] = scalar(total_paid_inr=paid)
    results[32] = scalar(collection_rate_pct=safe_ratio(paid, due))
    results[33] = scalar(overdue_payments=payment.Payment_Status.eq("Overdue").sum())
    matched = payment.merge(loan[["Loan_ID", "Loan_Product"]], on="Loan_ID", how="inner", validate="many_to_one")
    results[34] = matched.groupby("Loan_Product", dropna=False).Days_Past_Due.agg(
        payment_records="count", avg_days_past_due="mean").reset_index().sort_values("avg_days_past_due", ascending=False)
    results[35] = scalar(total_deposits=len(deposit))
    results[36] = scalar(total_principal_inr=deposit.Principal_Amount_INR.sum(min_count=1))
    results[37] = frequency(deposit, "Deposit_Product", "deposit_count")
    results[38] = deposit.groupby("Deposit_Product", dropna=False).Annual_Rate_Pct.mean().rename(
        "avg_rate_pct").reset_index().sort_values("avg_rate_pct", ascending=False)
    results[39] = scalar(total_invoice_inr=expense.Invoice_Amount_INR.sum(min_count=1))
    results[40] = sum_by(expense, "Department", "Invoice_Amount_INR", "total_invoice_inr")
    results[41] = sum_by(expense, "Expense_Category", "Invoice_Amount_INR", "total_invoice_inr")
    results[42] = expense.groupby("Approval_Status", dropna=False).agg(
        expense_count=("Expense_ID", "size"), total_invoice_inr=("Invoice_Amount_INR", "sum")).reset_index().sort_values(
        "expense_count", ascending=False)
    results[43] = scalar(digital_payments=len(digital), total_value_inr=digital.Txn_Amount_INR.sum(min_count=1))
    results[44] = frequency(digital, "Payment_Channel", "payment_count")
    results[45] = frequency(digital, "Device_Type", "payment_count")
    results[46] = digital.groupby("Payment_Channel", dropna=False).Response_Time_Seconds.mean().rename(
        "avg_response_seconds").reset_index().sort_values("avg_response_seconds", ascending=False)
    income = fin.Net_Interest_Income_INR_Crore + fin.Other_Income_INR_Crore
    results[47] = scalar(total_income_inr_crore=income.sum(min_count=1))
    results[48] = scalar(total_operating_expenses_inr_crore=fin.Operating_Expenses_INR_Crore.sum(min_count=1))
    results[49] = scalar(total_net_profit_inr_crore=fin.Net_Profit_INR_Crore.sum(min_count=1))
    results[50] = fin.assign(reporting_month=pd.to_datetime(fin.Reporting_Month).dt.to_period("M").astype(str),
                             income=income).groupby("reporting_month", dropna=False).agg(
        income_inr_crore=("income", "sum"), expenses_inr_crore=("Operating_Expenses_INR_Crore", "sum"),
        net_profit_inr_crore=("Net_Profit_INR_Crore", "sum")).reset_index()
    return {i: frame.round(2) for i, frame in results.items()}

def create_dashboard(results, output, source_label="Python / Pandas"):
    fig, axes = plt.subplots(2, 3, figsize=(16, 9), layout="constrained")
    fig.patch.set_facecolor("#F3F6F8")
    fig.suptitle("Banking analytics | " + source_label, color="#143149", fontsize=23, fontweight="bold")
    def bars(ax, frame, title, col, value, color="#167D83"):
        ordered = frame.sort_values(value, ascending=True)
        ax.barh(ordered[col].astype(str), ordered[value], color=color)
        ax.set_title(title, loc="left", fontweight="bold", color="#143149")
        ax.grid(axis="x", color="#D8E4E9", alpha=.7)
        ax.set_axisbelow(True)
    bars(axes[0,0], results[10], "Customers by segment", "Customer_Segment", "customer_count")
    bars(axes[0,1], results[23], "Transaction status", "Transaction_Status", "transaction_count")
    bars(axes[0,2], results[27], "Loans by product", "Loan_Product", "loan_count")
    bars(axes[1,0], results[40].assign(total_invoice_inr=lambda f:f.total_invoice_inr/1e7),
         "Expenses by department (INR crore)", "Department", "total_invoice_inr", "#996238")
    bars(axes[1,1], results[44], "Digital payments by channel", "Payment_Channel", "payment_count")
    trend=results[50]
    dates=pd.to_datetime(trend.reporting_month)
    for field, label, color in [("income_inr_crore","Income","#167D83"),("expenses_inr_crore","Expense","#996238"),("net_profit_inr_crore","Profit","#315F9A")]:
        axes[1,2].plot(dates, trend[field], label=label,color=color,linewidth=2)
    axes[1,2].set_title("Monthly financials (INR crore)",loc="left",fontweight="bold",color="#143149")
    axes[1,2].legend(frameon=False,fontsize=9)
    for ax in axes.flat:
        ax.spines[["top","right"]].set_visible(False)
        ax.tick_params(labelsize=9)
    fig.savefig(output,dpi=180,bbox_inches="tight",facecolor=fig.get_facecolor())
    plt.close(fig)

def run(input_file, output_dir):
    tables = pd.read_excel(input_file, sheet_name=None, engine="openpyxl", dtype=object)
    tables = {name: frame for name, frame in tables.items() if name[:2].isdigit()}
    assert len(tables)==11
    # Excel dates and numeric values retain their native Python types; convert numeric columns
    # explicitly so pandas performs numeric aggregation and preserves text identifiers.
    for frame in tables.values():
        for column in frame:
            nonnull = frame[column].dropna()
            if len(nonnull) and all(isinstance(v,(int,float)) for v in nonnull):
                frame[column] = pd.to_numeric(frame[column])
    results=analyze(tables)
    data_path=output_dir/"Python_PowerBI_Data"
    data_path.mkdir(parents=True,exist_ok=True)
    results_path=output_dir/"Python_Results"
    results_path.mkdir(parents=True,exist_ok=True)
    for name, frame in tables.items():
        frame.to_csv(data_path / ("_"+name+".csv"), index=False, encoding="utf-8-sig", date_format="%Y-%m-%d")
    # Single JSON file allows Power BI to reuse all 11 Python-prepared tables.
    json_tables = {}
    for csv_file in sorted(data_path.glob("*.csv")):
        with csv_file.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream)
            columns = next(reader)
            json_tables[csv_file.stem] = {
                "columns": columns,
                "rows": [[value if value != "" else None for value in row] for row in reader],
            }
    (output_dir / "Banking_Python_PowerBI_Data.json").write_text(
        json.dumps(json_tables, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )
    for number, frame in results.items():
        frame.to_csv(results_path/f"BQ{number:02}.csv",index=False,encoding="utf-8-sig")
    inventory=pd.DataFrame([{"Table":name,"Rows":len(frame),"Columns":len(frame.columns),
                             "Missing values":int(frame.isna().sum().sum()),
                             "Duplicate primary keys":int(frame.iloc[:,0].duplicated().sum())}
                            for name,frame in sorted(tables.items())])
    inventory.to_csv(results_path/"Data_Profile.csv",index=False)
    create_dashboard(results,output_dir/"Banking_Python_Dashboard.png")
    print(inventory.to_string(index=False))
    print("Total records:",sum(len(frame) for frame in tables.values()))
    print("Successful transactions:",results[20].to_dict("records")[0])
    print("50 business question outputs saved to",results_path)
    return tables,results

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--input",type=Path,default=Path("../04_Excel_Power_Query/Banking_Power_Query.xlsx"))
    parser.add_argument("--output",type=Path,default=Path("."))
    args=parser.parse_args()
    run(args.input,args.output)
