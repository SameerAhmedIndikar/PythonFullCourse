"""
Boxplot - Visualizing Data Distribution and Outliers
==================================================

What is a Boxplot?
------------------
A boxplot (or box-and-whisker plot) shows the distribution of a dataset through
five key statistics: minimum, first quartile (Q1), median, third quartile (Q3),
and maximum. It also highlights outliers.

How it works:
- Box shows interquartile range (IQR = Q3 - Q1)
- Line inside box shows median (Q2)
- Whiskers extend to 1.5 * IQR from Q1 and Q3
- Points beyond whiskers are outliers
- Can compare distributions across categories

Useful for:
- Comparing distributions between groups
- Identifying outliers and skewness
- Understanding data spread and central tendency
- Quick statistical summary visualization
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load built-in dataset
tips = sns.load_dataset('tips')

print("Tips dataset shape:", tips.shape)
print("\nFirst few rows:")
print(tips.head())

# Create basic boxplot
plt.figure(figsize=(10, 6))
sns.boxplot(data=tips, x='day', y='total_bill')
plt.title("Total Bill Distribution by Day of Week")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()

# Create boxplot with hue (grouping)
plt.figure(figsize=(12, 6))
sns.boxplot(data=tips, x='day', y='total_bill', hue='sex')
plt.title("Total Bill Distribution by Day and Gender")
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.legend(title='Gender')
plt.show()

# Create horizontal boxplot
plt.figure(figsize=(10, 6))
sns.boxplot(data=tips, y='day', x='tip', orient='h')
plt.title("Tip Distribution by Day of Week")
plt.xlabel("Tip Amount ($)")
plt.ylabel("Day")
plt.show()

# Create boxplot with additional points
plt.figure(figsize=(12, 6))
sns.boxplot(data=tips, x='time', y='total_bill', color='lightblue')
sns.stripplot(data=tips, x='time', y='total_bill', color='black', alpha=0.5)
plt.title("Total Bill Distribution by Meal Time (with individual points)")
plt.xlabel("Meal Time")
plt.ylabel("Total Bill ($)")
plt.show()

print("\nExplanation:")
print("1. First plot shows bill distribution across different days")
print("2. Second plot compares male vs female bills within each day")
print("3. Third plot shows horizontal boxplot for tip amounts")
print("4. Fourth plot combines boxplot with individual data points")
print("5. Each box shows median, quartiles, and potential outliers")
