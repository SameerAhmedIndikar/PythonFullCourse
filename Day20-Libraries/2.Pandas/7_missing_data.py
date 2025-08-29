# 7_missing_data.py - Handling Missing Data in Pandas

import pandas as pd
import numpy as np

# Create a DataFrame with missing data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, np.nan, 35, 28, np.nan],
    'City': ['New York', 'London', np.nan, 'Paris', 'Berlin'],
    'Salary': [50000, 60000, 70000, np.nan, 65000]
}

df = pd.DataFrame(data)
print("DataFrame with missing data:")
print(df)
print()

# Check for missing data
print("Checking for missing data with isnull():")
print(df.isnull())
print()

print("Count of missing data in each column:")
print(df.isnull().sum())
print()

# Dropping rows with missing data
print("Dropping rows with any missing data:")
dropped_rows = df.dropna()
print(dropped_rows)
print()

# Dropping columns with missing data
print("Dropping columns with any missing data:")
dropped_cols = df.dropna(axis=1)
print(dropped_cols)
print()

# Filling missing data with a specific value
print("Filling missing data with 0:")
filled_zero = df.fillna(0)
print(filled_zero)
print()

# Filling missing data with column mean (for numeric columns)
print("Filling missing Age values with mean:")
df['Age'].fillna(df['Age'].mean(), inplace=True)
print(df)
print()

# Reset the DataFrame to show the original missing data again
df = pd.DataFrame(data)
print("Resetting DataFrame to original state:")
print(df)
print()

# Forward fill (propagate last valid observation forward)
print("Forward filling missing data:")
filled_ffill = df.fillna(method='ffill')
print(filled_ffill)
print()

# Explanation:
# - np.nan represents missing data in pandas
# - isnull() detects missing values
# - dropna() removes rows or columns with missing data
# - fillna() fills missing data with specified values or methods
# - mean() calculates the average (useful for filling numeric missing values)
# - method='ffill' forward fills missing values with previous valid values
