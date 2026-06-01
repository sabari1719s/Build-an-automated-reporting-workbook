
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/sales_data.csv")

print(df.head())
print(df.info())

print(df.describe())
df.dropna(inplace=True)
df["Sales"] = pd.to_numeric(df["Sales"])
print(df.isnull().sum())
total_sales = df["Sales"].sum()

print("Total Sales:", total_sales)
avg_sales = df["Sales"].mean()

print("Average Sales:", avg_sales)
max_sales = df["Sales"].max()

print("Maximum Sales:", max_sales)
product_summary = df.groupby(
    "Product"
)["Sales"].sum()

print(product_summary)
region_summary = df.groupby(
    "Region"
)["Sales"].sum()

print(region_summary)
product_summary.plot(
    kind="bar"
)

plt.title(
    "Product Wise Sales"
)

plt.ylabel(
    "Sales Amount"
)

plt.tight_layout()

plt.savefig(
    "charts/product_sales.png"
)

plt.close()
region_summary.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title(
    "Region Wise Sales"
)

plt.savefig(
    "charts/region_sales.png"
)

plt.close()
writer = pd.ExcelWriter(
    "reports/Automated_Report.xlsx",
    engine="xlsxwriter"
)
df.to_excel(
    writer,
    sheet_name="Raw Data",
    index=False
)
product_summary.to_excel(
    writer,
    sheet_name="Product Summary"
)
region_summary.to_excel(
    writer,
    sheet_name="Region Summary"
)
kpi_df = pd.DataFrame({
    "Metric":[
        "Total Sales",
        "Average Sales",
        "Maximum Sale"
    ],
    "Value":[
        total_sales,
        avg_sales,
        max_sales
    ]
})
workbook = writer.book

chart_sheet = workbook.add_worksheet(
    "Charts"
)

chart_sheet.insert_image(
    "B2",
    "charts/product_sales.png"
)

chart_sheet.insert_image(
    "B25",
    "charts/region_sales.png"
)
writer.close()