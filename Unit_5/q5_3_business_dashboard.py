# Name: Alisha
# Roll Number: 10142
# Unit: 5
# Question Number: 5.3 - Executive Business Analytics Dashboard

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

np.random.seed(7)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([220, 235, 250, 245, 270, 290, 310, 305, 320, 340, 365, 400])  # in thousands
expenses = np.array([180, 190, 195, 200, 210, 220, 235, 240, 245, 255, 270, 290])
profit = revenue - expenses
ad_spend = np.array([12, 14, 15, 14, 18, 20, 22, 21, 24, 26, 30, 35])
categories = ["Electronics", "Clothing", "Grocery", "Home", "Sports"]
category_sales = [820, 640, 910, 480, 350]
order_values = np.random.normal(1500, 500, 400).clip(100)

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Executive Business Analytics Dashboard - 2026", fontsize=18, fontweight="bold")
k_fmt = FuncFormatter(lambda x, _: f"{x:.0f}K")

# 1. Line plot
ax = axes[0, 0]
ax.plot(months, revenue, marker="o", color="#2a9d8f", linewidth=2, label="Revenue")
ax.plot(months, expenses, marker="s", color="#e76f51", linewidth=2, linestyle="--", label="Expenses")
ax.fill_between(months, expenses, revenue, color="#2a9d8f", alpha=0.12)
ax.set_title("Monthly Revenue vs Expenses")
ax.set_xlabel("Month")
ax.set_ylabel("Amount (Rs. thousands)")
ax.yaxis.set_major_formatter(k_fmt)
ax.legend()

# 2. Scatter plot
ax = axes[0, 1]
sc = ax.scatter(ad_spend, profit, c=profit, cmap="viridis", s=90, edgecolor="k", label="Months")
m, b = np.polyfit(ad_spend, profit, 1)
ax.plot(ad_spend, m * ad_spend + b, color="crimson", linestyle="--", label="Trend line")
ax.set_title("Ad Spend vs Profit")
ax.set_xlabel("Ad spend (Rs. thousands)")
ax.set_ylabel("Profit (Rs. thousands)")
fig.colorbar(sc, ax=ax, label="Profit")
ax.legend()

# 3. Bar chart
ax = axes[1, 0]
bars = ax.bar(categories, category_sales, color=["#264653", "#2a9d8f", "#e9c46a", "#f4a261", "#e76f51"], label="Sales")
ax.bar_label(bars, padding=3)
ax.set_title("Category-wise Sales")
ax.set_xlabel("Category")
ax.set_ylabel("Sales (Rs. thousands)")
ax.legend()

# 4. Histogram
ax = axes[1, 1]
ax.hist(order_values, bins=20, color="#6a4c93", edgecolor="white", label="Orders")
ax.axvline(order_values.mean(), color="orange", linewidth=2, label=f"Mean = {order_values.mean():.0f}")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order value (Rs.)")
ax.set_ylabel("Number of orders")
ax.legend()

plt.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=200)
print("Saved dashboard.png")
plt.show()
