"""
Introduction to Seaborn - A Simple Guide
=========================================

What is Seaborn?
----------------
Seaborn is a Python data visualization library built on top of matplotlib.
It makes it easy to create beautiful and informative statistical graphics.

Key Features:
- Works with pandas DataFrames
- Creates attractive plots with minimal code
- Built-in themes and color palettes
- Statistical plotting functions

Installation:
pip install seaborn pandas matplotlib

Basic Usage Pattern:
1. Import libraries
2. Load or create data
3. Create plot with simple function call
4. Customize if needed
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set style for better looking plots
sns.set_style("whitegrid")

# Create simple sample data
data = pd.DataFrame({
    'x': np.random.randn(100),
    'y': np.random.randn(100)
})

# Create a simple scatter plot
plt.figure(figsize=(8, 6))
sns.scatterplot(data=data, x='x', y='y')
plt.title("Simple Seaborn Scatter Plot")
plt.show()

print("This is your first Seaborn plot!")
print("The code creates random data and displays it as a scatter plot.")
