"""
Pie Charts with Matplotlib
=========================

Pie charts show parts of a whole - perfect for percentages and proportions.
Each slice represents a category, and the size shows its share of the total.

How Pie Charts Work:
- A circle divided into slices like a pizza
- Each slice angle = (category value / total) × 360 degrees
- Great for showing percentages and comparing parts to the whole

Real-world example: Budget breakdown, market share, survey results, time allocation
"""

import matplotlib.pyplot as plt

# Simple pie chart data
activities = ['Sleep', 'Work', 'Eat', 'Code', 'Study']
hours = [8, 8, 2, 4, 2]  # Hours per day

plt.figure(figsize=(10, 8))

# Create pie chart
colors = ["#f80101", "#8bc407", "#cfe601", "#9841e9", "#0213FF"]
explode = (0, 0, 0, 0, 0)  # Slightly separate first two slices

plt.pie(hours, labels=activities, colors=colors, autopct='%1.1f%%',
        startangle=90, explode=explode, shadow=True)

# Add title
plt.title("Daily Time Distribution")
plt.axis('equal')  # Makes the pie circular

plt.tight_layout()
plt.show()

print("Pie chart created successfully!")
print("Shows how daily time is divided among activities")
print("Work and Sleep take the largest slices (33.3% each)")
