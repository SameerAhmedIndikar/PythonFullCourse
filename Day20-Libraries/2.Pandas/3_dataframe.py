# 3_dataframe.py - Understanding Pandas DataFrame

import pandas as pd

# What is a DataFrame?
# A DataFrame is a two-dimensional labeled data structure with columns of 
# potentially different types. It's like a spreadsheet or SQL table.

# Creating a DataFrame from a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 28],
    'City': ['New York', 'London', 'Tokyo', 'Paris'],
    'Salary': [50000, 60000, 70000, 55000],
    'Planets': ['Mars','Earth','Pandora','Jupiter']
}

df = pd.DataFrame(data)
print("Basic DataFrame:")
print(df)
print()

# Accessing columns
print("Accessing the 'Name' column:")
print(df['Name'])
print()

# Accessing multiple columns
print("Accessing 'Name' and 'Salary' columns:")
print(df[['Name', 'Salary']])
print()

# Accessing rows by index
print("Accessing the first row using iloc:")
print(df.iloc[0])
print()

# Accessing a specific cell
print("Accessing Alice's salary:")
print(df.loc[0, 'Salary'])
print()

# Adding a new column
df['Bonus'] = df['Salary'] * 0.1
print("DataFrame with new 'Bonus' column:")
print(df)
print()

# Basic DataFrame information
print("DataFrame info:")
print(df.info())
print()

# Explanation:
# - pd.DataFrame() creates a DataFrame from various data structures
# - Columns can be accessed using bracket notation
# - Rows can be accessed using iloc (by position) or loc (by label)
# - New columns can be added by assignment
# - info() provides basic information about the DataFrame
