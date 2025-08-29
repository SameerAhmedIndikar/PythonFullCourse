# 1.Create a program that uses the math module to calculate the area of a circle given a radius.

# import math

# radius = float(input("Enter the radius: "))
# area = math.pi * math.pow(radius, 2)
# print(f"Area of the circle: {area:.2f}")

#-------------------------------------------------------------------
# 2.Create a program that prints the current year and month using the datetime module.

# import datetime

# now = datetime.datetime.now()
# print("Current Year:", now.year)
# print("Current Month:", now.strftime('%B'))

#-------------------------------------------------------------------
# 3.Create a user-defined module named calculator.py with add and subtract functions. Import and use them.

# import ExcersizeCalculator

# print("Addition:", ExcersizeCalculator.add(10, 5))
# print("Subtraction:", ExcersizeCalculator.subtract(10, 5))

#-------------------------------------------------------------------
# 4.Write a program that uses the third-party emoji module to print a smiley face. (Assume it's installed via pip)

# import emoji

# print(emoji.emojize("Good job! :thumbs_up:"))


#-------------------------------------------------------------------
# 5.Create a program that lists all installed pip packages with their versions.

# In terminal-run: pip list to see the list of installed packages.
# Or For Program below, you can use the pkg_resources module to list installed packages.
# and before install setuptools : pip install setuptools 
# import pkg_resources

# for dist in pkg_resources.working_set:
#     print(dist.project_name, dist.version)

#-------------------------------------------------------------------
# 6.Write a small one-liner code that can be tested directly in the Python shell.

# name = "Sameer"
# print(f"Welcome, {name.upper()}!")



#-------------------------------------------------------------------
# 7.Show an example of IndentationError and how to fix it.

# num = 10
# if num > 5:
# print("Greater than 5")  # ❌ No indentation
