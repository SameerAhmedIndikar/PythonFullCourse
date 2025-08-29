# 6_groupby.py - GroupBy and Aggregations in Pandas

import pandas as pd

# Create a sample DataFrame
data = { 
    'Department': ['HR', 'IT', 'HR', 'IT', 'Finance', 'Finance', 'IT'],
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace'],
    'Salary': [50000, 60000, 55000, 65000, 70000, 75000, 62000],
    'Experience': [2, 5, 3, 7, 8, 10, 4]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print()

# Grouping by Department
grouped = df.groupby('Department')
print("GroupBy object:")
print(grouped)
print()

# Calculating mean salary by department
print("Mean salary by department:")
mean_salary = grouped['Salary'].mean()
print(mean_salary)
print()

# Multiple aggregations
print("Multiple aggregations on Salary:")
aggregations = grouped['Salary'].agg(['mean', 'min', 'max', 'sum'])
print(aggregations)
print()

# Grouping by multiple columns (if we had more columns)
# Adding a column for demonstration
df['Seniority'] = ['Junior', 'Senior', 'Junior', 'Senior', 'Senior', 'Senior', 'Junior']
grouped_multi = df.groupby(['Department', 'Seniority'])

print("Mean salary by Department and Seniority:")
mean_salary_multi = grouped_multi['Salary'].mean()
print(mean_salary_multi)
print()

# Reset index to convert grouped data back to DataFrame
print("Reset index to convert to DataFrame:")
reset_df = mean_salary_multi.reset_index()
print(reset_df)
print()

# Explanation:
# - groupby() groups rows based on column values
# - Aggregations like mean(), min(), max(), sum() can be applied to groups
# - agg() allows multiple aggregations at once
# - Multiple columns can be used for grouping
# - reset_index() converts grouped results back to regular DataFrame
