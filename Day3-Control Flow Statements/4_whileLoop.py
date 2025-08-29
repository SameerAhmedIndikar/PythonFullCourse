# While loop Syntax:
# while condition:
#     # code block

#----------------------------------------------------
# A while loop is used to execute a block of code as long as the condition is true.

count = 1

while count <= 5:
    print("Count is:", count)
    count += 1

# -----------------------------------------------------
# The while loop is used when the number of iterations is not known in advance.

# i = 1
# while i <= 5:
#     print(i)
# Missing i += 1
# This will create an infinite loop and the program will not terminate.
# To avoid this, we need to increment the value of i in each iteration. 
# Otherwise, the loop will run indefinitely.



# -----------------------------------------------------
# Password validation program
password = ""

while password != "python123":
    password = input("Enter password: ")

print("Access granted!")
# The above code will keep asking for the password until the correct password is entered.
# Once the correct password is entered, it will print "Access granted!".