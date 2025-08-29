"""
Countplot - Visualizing Categorical Data Counts
=============================================

What is a Countplot?
------------------
A countplot displays the frequency of categories in a categorical variable.
It's like a bar chart that automatically counts how many times each category appears.

How it works:
- Automatically counts occurrences of each category
- Creates bars proportional to the count
- Can be grouped by another categorical variable
- Shows exact counts on bars when annotated

Useful for:
- Understanding category distribution
- Comparing frequencies between groups
- Identifying most/least common categories
- Quick data exploration
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load built-in dataset
titanic = sns.load_dataset('titanic')

print("Titanic dataset shape:", titanic.shape)
print("\nUnique values in 'class' column:")
print(titanic['class'].value_counts())

# Create basic countplot
plt.figure(figsize=(10, 6))
sns.countplot(data=titanic, x='class')
plt.title("Count of Passengers by Ticket Class")
plt.xlabel("Ticket Class")
plt.ylabel("Number of Passengers")
plt.show()

# Create countplot with hue (grouping)
plt.figure(figsize=(12, 6))
sns.countplot(data=titanic, x='class', hue='survived')
plt.title("Passenger Count by Class and Survival Status")
plt.xlabel("Ticket Class")
plt.ylabel("Number of Passengers")
plt.legend(title='Survived', labels=['No', 'Yes'])
plt.show()

# Create horizontal countplot
plt.figure(figsize=(10, 6))
sns.countplot(data=titanic, y='embark_town')
plt.title("Count of Passengers by Embarkation Town")
plt.xlabel("Number of Passengers")
plt.ylabel("Embarkation Town")
plt.show()

print("\nExplanation:")
print("1. First plot shows simple count of passengers by ticket class")
print("2. Second plot groups by survival status within each class")
print("3. Third plot shows horizontal bars for embarkation towns")
print("4. Each bar height represents the count of observations")
