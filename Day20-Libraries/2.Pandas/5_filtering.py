# 5_filtering.py - Filtering Rows with Conditions in Pandas

import pandas as pd

# Create a sample DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['New York', 'London', 'Tokyo', 'Paris', 'Berlin'],
    'Salary': [50000, 60000, 70000, 55000, 65000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print()

# Filtering rows based on a single condition
print("People older than 30:")
filtered_df = df[df['Age'] > 30]
print(filtered_df)
print()

# Filtering rows based on multiple conditions (AND)
print("People older than 25 with salary greater than 55000:")
filtered_df = df[(df['Age'] > 25) & (df['Salary'] > 55000)]
print(filtered_df)
print()

# Filtering rows based on multiple conditions (OR)
print("People younger than 30 OR salary less than 55000:")
filtered_df = df[(df['Age'] < 30) | (df['Salary'] < 55000)]
print(filtered_df)
print()

# Filtering rows using isin() method
print("People from London or Paris:")
filtered_df = df[df['City'].isin(['London', 'Paris'])]
print(filtered_df)
print()

# Filtering rows using string methods
print("People whose names start with 'A' or 'B':")
filtered_df = df[df['Name'].str.startswith(('A', 'B'))]
print(filtered_df)
print()

# Explanation:
# - Filtering uses boolean indexing: df[condition]
# - Multiple conditions use & (AND) and | (OR) operators
# - Parentheses are required around each condition when combining
# - isin() method checks if values are in a list
# - str.startswith() is a string method for pattern matching
