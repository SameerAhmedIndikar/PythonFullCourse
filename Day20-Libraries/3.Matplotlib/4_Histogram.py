"""
Histograms with Matplotlib
=========================

Histograms show the distribution of data - how often different values appear.
They group data into ranges (bins) and count how many values fall into each range.

How Histograms Work:
- Data is divided into equal-sized ranges called "bins"
- The height of each bar shows how many values are in that range
- Shows patterns like normal distribution, skewness, or outliers

Real-world example: Test scores distribution, heights of people, ages in a population
"""

import matplotlib.pyplot as plt
import numpy as np

# Create sample data - test scores
np.random.seed(42)  # For consistent results
scores = np.random.normal(75, 15, 1000)  # 1000 scores, mean=75, std=15

plt.figure(figsize=(12, 5))

# First plot - basic histogram
plt.subplot(1, 2, 1)
plt.hist(scores, bins=20, color='skyblue', edgecolor='black', alpha=0.7)
plt.title("Test Scores Distribution")
plt.xlabel("Score")
plt.ylabel("Number of Students")
plt.grid(True, alpha=0.3)

# Second plot - with different number of bins
plt.subplot(1, 2, 2)
plt.hist(scores, bins=10, color='red', edgecolor='black', alpha=0.7)
plt.title("Test Scores (Fewer Bins)")
plt.xlabel("Score")
plt.ylabel("Number of Students")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("Histogram created successfully!")
print("Shows how test scores are distributed")
print("Most students scored around 70-80 (tallest bars)")
