"""Connect MySQL to Python, execute the 50 banking queries and render a subplot dashboard.

Run in 08_Python_Analysis:
    python -m pip install pandas matplotlib mysql-connector-python
    python Banking_SQL_Python_Analysis.py
The password is requested interactively and never stored in this script.
"""
import argparse
from getpass import getpass
from pathlib import Path
import re

import pandas as pd
from Banking_Python_Analysis import create_dashboard

def run_queries(connection, sql_path, output_dir):
    sql_text = sql_path.read_text(encoding="utf-8-sig")
    statements = re.findall(r"^-- BQ(\d+): (.*?)\n(.*?);", sql_text, re.M | re.S)
    if len(statements) != 50:
        raise ValueError("Expected 50 business queries in Banking_SQL_Analysis.sql")
    output_dir.mkdir(parents=True, exist_ok=True)
    results = {}
    cursor = connection.cursor()
    try:
        for number, _, query in statements:
            cursor.execute(query.strip())
            columns = [column[0] for column in cursor.description]
            result = pd.DataFrame(cursor.fetchall(), columns=columns)
            # MySQL DECIMAL arrives as Decimal; convert for charting.
            for column in result.columns:
                result[column] = result[column].map(
                    lambda value: float(value) if value is not None and type(value).__name__ == "Decimal" else value)
            results[int(number)] = result
            result.to_csv(output_dir / f"BQ{int(number):02}.csv", index=False, encoding="utf-8-sig")
    finally:
        cursor.close()
    create_dashboard(results, output_dir / "Banking_SQL_Python_Dashboard.png", "MySQL / Python")
    print("Completed 50 MySQL queries. Results:", output_dir)
    return results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=3306)
    parser.add_argument("--user", default="powerbi_user")
    parser.add_argument("--database", default="banking_analytics")
    parser.add_argument("--sql", type=Path, default=Path("../06_SQL_Analysis/Banking_SQL_Analysis.sql"))
    parser.add_argument("--output", type=Path, default=Path("SQL_Python_Results"))
    args = parser.parse_args()
    import mysql.connector
    connection = mysql.connector.connect(host=args.host, port=args.port, user=args.user,
                                         password=getpass("MySQL password: "), database=args.database)
    try:
        run_queries(connection, args.sql, args.output)
    finally:
        connection.close()

if __name__ == "__main__":
    main()
