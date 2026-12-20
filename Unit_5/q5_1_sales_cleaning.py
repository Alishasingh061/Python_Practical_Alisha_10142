# Name: Alisha
# Roll Number: 10142
# Unit: 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015],
    "Date": pd.date_range("2026-01-05", periods=15, freq="3D"),
    "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West", "South", "North",
               "East", "West", "South", "North", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", np.nan,
                 "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing"],
    "Product": ["Laptop", "Jeans", "Rice", "Phone", "T-Shirt", "Oil", "Tablet", "Jacket", "Jeans", "Sugar",
                "Laptop", "Shoes", "Rice", "Phone", "Jacket"],
    "Units_Sold": [5, 12, 40, 8, np.nan, 25, 6, 10, 15, 30, 4, np.nan, 50, 7, 9],
    "Unit_Price": [55000, 1800, 60, 30000, 500, 150, np.nan, 2500, 1800, 45, 55000, 3000, 60, np.nan, 2500],
}
df = pd.DataFrame(data)
# add 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[4, 9]]], ignore_index=True)
print("RAW DATA (rows with NaN or duplicates included):")
print(df, "\n")
print("Missing values per column:\n", df.isna().sum(), "\n")

# Remove duplicates
print("Duplicate rows found:", df.duplicated().sum())
df = df.drop_duplicates().reset_index(drop=True)

# Impute: median for numeric, mode for categorical
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Series arithmetic with alignment
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
df = df.set_index("Order_ID")

print("\nCLEANED DATA:\n", df)

# loc / iloc
print("\nloc  - East region, selected columns:")
print(df.loc[df["Region"] == "East", ["Product", "Total_Sales"]])
print("\niloc - first 3 rows, first 4 columns:")
print(df.iloc[:3, :4])
print("\nOrders with Total_Sales > 100000:")
print(df.loc[df["Total_Sales"] > 100000, ["Product", "Total_Sales"]])

# Grouped summaries
print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df.describe())

df.to_csv("cleaned_sales.csv")
print("\nSaved cleaned_sales.csv")
