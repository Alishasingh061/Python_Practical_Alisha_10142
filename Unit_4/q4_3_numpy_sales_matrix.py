# Name: Alisha
# Roll Number: 10142
# Unit: 4
# Question Number: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)
stores = ["Delhi", "Mumbai", "Indore", "Pune"]

# 1D array of 120 values -> (30, 4) matrix and (3, 10, 4) view
flat = np.random.randint(500, 5000, size=120).astype(float)
matrix = flat.reshape(30, 4)
weekly = matrix.reshape(3, 10, 4)
print("1D shape:", flat.shape, "| matrix:", matrix.shape, "| weekly view:", weekly.shape)

# Introduce a few invalid values (to be fixed later)
matrix[3, 1] = -999
matrix[12, 2] = -999
matrix[25, 0] = -999

# Statistics
print("\nColumn-wise (per store):")
for i, s in enumerate(stores):
    col = matrix[:, i]
    print(f"  {s:<7} sum={col.sum():>10.0f} mean={col.mean():>8.2f} std={col.std():>8.2f} best day={col.argmax() + 1}")
print("\nRow-wise: day with highest total sales ->", matrix.sum(axis=1).argmax() + 1)
print("Row-wise: first 5 daily totals:", matrix.sum(axis=1)[:5])

# Replace invalid values with the column median (masked median)
mask = matrix < 0
print("\nInvalid entries found:", mask.sum())
masked = np.ma.masked_array(matrix, mask=mask)
medians = np.ma.median(masked, axis=0).data
clean = np.where(mask, medians, matrix)
print("Column medians used:", medians)

# Slicing
weekly = clean.reshape(3, 10, 4)  # cleaned weekly view
print("\nWeek 2, store Indore (10 days):", weekly[1, :, 2])
print("Days 1-7, all stores:\n", clean[:7])

# Boolean indexing: outliers above 90th percentile
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile = {p90:.1f}; {outliers.size} outlier values:", np.sort(outliers))

# Broadcasting
share = clean / clean.sum(axis=1, keepdims=True) * 100  # % share per day
with_tax = clean * 1.18                                 # add 18% tax
normalised = (clean - clean.mean(axis=0)) / clean.std(axis=0)  # z-score per store
print("\nPercentage share on day 1:", np.round(share[0], 2))
print("Day 1 with 18% tax       :", np.round(with_tax[0], 2))
print("Normalised (z) day 1     :", np.round(normalised[0], 2))
