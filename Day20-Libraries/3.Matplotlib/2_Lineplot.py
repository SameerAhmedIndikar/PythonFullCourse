"""
Line Plots with Matplotlib
=========================

Line plots are perfect for showing trends over time or relationships between numbers.
They connect data points with straight lines, making patterns easy to see.

How Line Plots Work:
- Each point has an x (horizontal) and y (vertical) value
- Points are connected in order from left to right
- The slope of the line shows how fast values change

Real-world example: Stock prices over time, temperature changes during the day
"""

import matplotlib.pyplot as plt
import numpy as np

# Method 1: Simple line with two lists
days = [1, 2, 3, 4, 5, 6, 7]
temperature = [20, 22, 25, 23, 26, 28, 30]

plt.figure(figsize=(12, 5))

# First subplot - basic line
plt.subplot(1, 2, 1)  # 1 row, 2 columns, first plot
plt.plot(days, temperature, 'b-o', linewidth=2, markersize=8)
plt.title("Daily Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.grid(True, alpha=0.3)

# Method 2: Using numpy for smoother lines
x = np.linspace(0, 10, 100)  # 100 points from 0 to 10
y = np.sin(x)  # Math function creating wave pattern

plt.subplot(1, 2, 2)
plt.plot(x, y, 'r-', linewidth=2)
plt.title("Smooth Sine Wave")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("Line plots created successfully!")
print("Left plot shows daily temperature changes")
print("Right plot shows a smooth mathematical wave")
