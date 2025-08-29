"""
Introduction to Matplotlib
==========================

This is your first step into data visualization with Python!
Matplotlib is a plotting library that helps you create beautiful charts and graphs.

What is Matplotlib?
- It's like a digital art canvas for data
- You can draw lines, bars, scatter plots, and more
- It turns boring numbers into colorful pictures

How does it work?
1. First, we import matplotlib
2. Then we create some data (like x and y coordinates)
3. Finally, we tell matplotlib to draw it

Think of it like drawing on graph paper - you have x (horizontal) and y (vertical) axes,
and you plot points to create shapes and patterns!
"""

# Import the library we need
import matplotlib.pyplot as plt

# Create some simple data
# These are like points on your graph
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Create the plot
plt.figure(figsize=(8, 6))  # Make the figure a good size
plt.plot(x, y, marker='o')  # Draw lines with circle markers

# Add labels so people know what they're looking at
plt.title("My First Plot - Simple Line Graph")
plt.xlabel("X Axis (Horizontal)")
plt.ylabel("Y Axis (Vertical)")

# Show a grid to make reading easier
plt.grid(True, alpha=0.3)

# Display the plot
plt.tight_layout()  # Makes sure everything fits nicely
plt.show()

print("Congratulations! You just created your first matplotlib plot!")
print("This shows a simple line going from bottom-left to top-right.")
