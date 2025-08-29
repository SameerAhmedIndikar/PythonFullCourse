"""
Bar Plots with Matplotlib
========================

Bar plots are great for comparing different categories or showing counts.
Each bar represents a category, and the height shows its value.

How Bar Plots Work:
- Bars are vertical rectangles (columns) or horizontal rectangles (bars)
- The length/height of each bar represents the value
- Easy to compare values at a glance

Real-world example: Comparing sales of different products, showing population by country
"""

import matplotlib.pyplot as plt

# Simple bar plot data
fruits = ['Apple', 'Banana', 'Orange', 'Grapes', 'Mango']
sales = [120, 90, 75, 60, 45]

plt.figure(figsize=(10, 6))

# Create vertical bar plot
plt.bar(fruits, sales, color=['red', 'yellow', 'orange', 'purple', 'green'])

# Add labels
plt.title("Fruit Sales Comparison")
plt.xlabel("Fruits")
plt.ylabel("Number of Sales")
plt.grid(True, alpha=0.3, axis='y')

# Rotate labels if needed
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

print("Bar plot created successfully!")
print("Each bar shows how many of each fruit were sold")
print("Apple has the tallest bar = most sales")
