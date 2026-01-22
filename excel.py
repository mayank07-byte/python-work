# Experiment 1: Import and Export Data using Pandas

import pandas as pd

# Import data (replace 'input.csv' with your dataset file)
df = pd.read_csv("input.csv")

# Display details of dataset
print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])
print("\nFirst Five Rows:\n", df.head())
print("\nSize of Dataset (total elements):", df.size)
print("\nMissing Values in Each Column:\n", df.isnull().sum())

# Numerical column analysis
print("\nSum of Numerical Columns:\n", df.sum(numeric_only=True))
print("\nAverage (Mean) of Numerical Columns:\n", df.mean(numeric_only=True))
print("\nMinimum Values of Numerical Columns:\n", df.min(numeric_only=True))
print("\nMaximum Values of Numerical Columns:\n", df.max(numeric_only=True))

# Export data to new CSV file
df.to_csv("output.csv", index=False)
print("\nData exported successfully to 'output.csv'")

