"""
Heatmap - Visualizing Data in Matrix Format
==========================================

What is a Heatmap?
------------------
A heatmap displays data as a color-encoded matrix where values are represented
by different colors. It's perfect for showing patterns and correlations in
large datasets.

How it works:
- Uses color intensity to represent data values
- Darker/brighter colors indicate higher/lower values
- Great for correlation matrices and frequency tables
- Includes color bar legend for reference

Useful for:
- Correlation analysis between variables
- Visualizing missing data patterns
- Comparing multiple categories
- Identifying trends in large datasets
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Load built-in dataset
flights = sns.load_dataset('flights')

print("Flights dataset shape:", flights.shape)
print("\nFirst few rows:")
print(flights.head())

# Create pivot table for heatmap
flights_pivot = flights.pivot(index="month", columns="year", values="passengers")

# Create heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(flights_pivot, annot=True, fmt="d", cmap="YlOrRd")
plt.title("Flight Passengers Heatmap")
plt.xlabel("Year")
plt.ylabel("Month")
plt.show()

# Create correlation heatmap with iris dataset
iris = sns.load_dataset('iris')
iris_numeric = iris.drop('species', axis=1)

plt.figure(figsize=(8, 6))
sns.heatmap(iris_numeric.corr(), annot=True, cmap='coolwarm', center=0)
plt.title("Iris Dataset Correlation Heatmap")
plt.show()

print("\nExplanation:")
print("1. First heatmap shows passenger counts with numbers in cells")
print("2. Second heatmap shows correlation between iris flower measurements")
print("3. Color intensity indicates value strength")
print("4. Annot=True shows actual values in cells")
