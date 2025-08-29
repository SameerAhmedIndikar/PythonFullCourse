# 2_series.py - Understanding Pandas Series

import pandas as pd

# What is a Series?
# A Series is a one-dimensional labeled array that can hold any data type.
# It's like a column in a spreadsheet or a single column in a DataFrame.

# Creating a Series from a list
data_list = [10, 20, 30, 40, 50]
series_from_list = pd.Series(data_list)
print("Series from a list:")
print(series_from_list)
print()

# Creating a Series with custom index
data_dict = {'A': 100, 'B': 200, 'C': 300, 'D': 400}
series_from_dict = pd.Series(data_dict)
print("Series from a dictionary:")
print(series_from_dict)
print()

# Accessing elements in a Series
print("Accessing element by index label 'B':")
print(series_from_dict['B'])
print()

print("Accessing multiple elements:")
print(series_from_dict[['A', 'C']])
print()

# Basic operations on Series
print("Adding 10 to each element:")
print(series_from_dict + 10)
print()

# Explanation:
# - pd.Series() creates a Series from various data types
# - Series can have custom index labels (default is 0, 1, 2, ...)
# - Elements can be accessed by index labels
# - Mathematical operations apply to all elements

data = {
    'Name': ['Alice', 'Bob'],
    'Age': [25, 30]
}

df = pd.DataFrame(data)
print(df)
