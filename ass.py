import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

writer = pd.ExcelWriter(
    "reports/Automated_Report.xlsx",
    engine="xlsxwriter"
)

print("Excel Workbook Created Successfully")