# # Basic for loop program
# fruits = ["apple", "banana", "mango","orange","strawberry"]

# for f in fruits:
#     print("I like", f)

#---------------------------------------------------
# Range function
# The range function is used to generate a sequence of numbers. It can take one, two or three arguments.
# The first argument is the starting number, the second argument is the ending number and the third argument is the step size.
# range(start, end, step)
# The start number is inclusive and the end number is exclusive.
# The step size is optional and defaults to 1.

#----------------------------------------------------
# Example of range function with one argument
# The range function generates numbers from 0 to n-1.
# for i in range(5):
#     print(i)

# Example of range function with two arguments
# The range function generates numbers from start to end-1.
# for i in range(2, 5):
#     print(i)


# Example of range function with three arguments
# The range function generates numbers from start to end-1 with a step size of 2.
for i in range(2, 10, 2):
    print(i)


# Example of range function with negative step size
# The range function generates numbers from start to end+1 with a step size of -1.
for i in range(10, 0, -1):
    print(i)

    