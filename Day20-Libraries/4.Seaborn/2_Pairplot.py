"""
Pairplot - Visualizing Relationships Between Variables
===================================================

What is a Pairplot?
------------------
A pairplot (or scatterplot matrix) shows relationships between multiple variables
in a dataset. It creates a grid of scatter plots showing each pair of variables.

How it works:
- Diagonal plots show distribution of single variables (histogram or KDE)
- Off-diagonal plots show relationships between pairs of variables
- Different colors can represent different categories

Useful for:
- Exploring relationships between multiple numeric variables
- Identifying patterns and correlations
- Detecting outliers
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Load built-in dataset
iris = sns.load_dataset('iris')

print("Dataset shape:", iris.shape)
print("\nFirst few rows:")
print(iris.head())

# Create basic pairplot
# plt.figure(figsize=(10, 8))
# sns.pairplot(iris)
# plt.suptitle("Basic Pairplot of Iris Dataset", y=1.02)
# plt.tight_layout()
# plt.show()

# Create enhanced pairplot with species coloring
plt.figure(figsize=(1, 1))
sns.pairplot(iris, hue='species', diag_kind='hist', markers=['o', 's', 'D'])
plt.suptitle("Pairplot with Species Coloring", y=1.02)
plt.tight_layout()
plt.show()

print("\nExplanation:")
print("1. First plot shows all relationships without color coding")
print("2. Second plot uses different colors for each iris species")
print("3. Diagonal shows distribution of each feature")
print("4. Off-diagonal shows scatter plots between features")
