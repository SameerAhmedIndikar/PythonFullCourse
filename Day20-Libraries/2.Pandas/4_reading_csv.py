# 4_reading_csv.py - Reading CSV Files with Pandas

import pandas as pd

# Create a sample CSV file for demonstration
sample_data = """ Name,Age,City,Salary
Alice,25,New York,50000
Bob,30,London,60000
Charlie,35,Tokyo,70000
David,28,Paris,55000
Eve,32,Berlin,65000 """

# Write the sample data to a CSV file
with open('sample_data.csv', 'w') as f:
    f.write(sample_data)

# Reading a CSV file into a DataFrame
df = pd.read_csv('sample_data.csv')
print("DataFrame from CSV file:")
print(df)
print()

# Display basic information about the DataFrame
print("First 3 rows using head():")
print(df.head(3))
print()

print("Last 2 rows using tail():")
print(df.tail(2))
print()

# Display column names
print("Column names:")
print(df.columns)
print()

# Display data types of each column
print("Data types:")
print(df.dtypes)
print()

# Explanation:
# - pd.read_csv() reads a CSV file into a DataFrame
# - head(n) displays the first n rows (default is 5)
# - tail(n) displays the last n rows (default is 5)
# - columns attribute shows column names
# - dtypes attribute shows data types of each column

# Clean up the sample CSV file
import os
os.remove('sample_data.csv')
