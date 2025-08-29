# 1_intro.py - Introduction to Pandas

# Import pandas library
import pandas as pd

# What is Pandas?
# Pandas is a powerful Python library for data manipulation and analysis.
# It provides data structures like DataFrame and Series for handling structured data.

# Key Features of Pandas:
# 1. Easy handling of missing data
# 2. Data filtering and selection
# 3. Grouping and aggregation of data
# 4. Reading and writing data from various formats (CSV, Excel, SQL, etc.)
# 5. Time series functionality

# Example: Creating a simple DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}

df = pd.DataFrame(data)
print("Basic DataFrame example:")
print(df)

# Explanation:
# - pd.DataFrame() creates a DataFrame from a dictionary
# - The dictionary keys become column names
# - The dictionary values become column data
# - DataFrames display in a tabular format with row indices
