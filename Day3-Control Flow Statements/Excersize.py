# 1. Write a simple program for Cyberbullying
# c1 = "hate"
# c2 = "beat"
# c3 = "kill" 

# message = input("Enter your comment:")

# if (c1 in message) or (c2  in message) or (c3 in message):
#     print("This is cyberbullying as it contains:")
# else:
#     print("This is not cyberbullying")


# 1.1. Cyberbullying with for loop

# c1 = "hate"
# c2 = "beat"
# c3 = "kill"

# message = input("Enter your comment:")

# for word in [c1, c2, c3]:
#     if word in message:
#         print(f'This is cyberbullying as you have used the word "{word}"')
#         break
# else:
#     print("This is not cyberbullying")


#------------------------------------------------------------------------
# 2.   Write a program to check if the username has minimum 10 characters

# Name = input("Enter your name:")

# if len(Name) >= 10:
#     print("Your name is valid.")    

# else:   
#     print("Your name is not valid.")


#------------------------------------------------------------------------
# 3. Write a program to check if name is present in the list of names
# names = ["John", "Jane", "Doe", "Alice", "Bob"]

# name = input("Enter your name:")

# if name in names:
#     print("Your name is present in the list.")
# else:
#     print("Your name is not present in the list.")

# ------------------------------------------------------------------------
# 4. Write a program to check if the string is present in the post or not
# sentence = "I love programming in Python. Python is a great language."
# Instead you can also use the input function to get the sentence from the user.
# if "Python" in sentence:
#     print("The post is a python sentence")
# else:
#     print("The post is not a python sentence") 

# ------------------------------------------------------------------------
# 5.Write a program for a for loop to print the numbers from 1 to 10
# for i in range(1, 11):
#     print(i)

# The above code uses a for loop to print the numbers from 1 to 10.
# The code uses the range function to generate the numbers from 1 to 10.




# -----------------------------------------------------------------------
# 6. Write a program for a while loop to print the numbers from 1 to 10
# i = 1
# while i <= 10:
#     print(i)
#     i += 1
# The above code uses a while loop to print the numbers from 1 to 10.
# The code uses a while loop to check the condition and print the numbers from 1 to 10. 
# The code uses the print function to display the output.
# The code uses the increment operator to increment the value of i in each iteration.
# The code uses the comparison operator to check the condition.

# ------------------------------------------------------------------------
# 7. Write a program to check if the number is even or odd
# number = int(input("Enter a number: "))


# if number % 2 == 0:
#     print("The number is even.")
# else:
#     print("The number is odd.")
# The above code checks if the number is even or odd.
# The code uses the modulus operator to check if the number is even or odd.
# The code uses the input function to get the number from the user.

# ----------------------------------------------------------------------
# 8. Write a program to check if the number is prime or not
# number = int(input("Enter a number: "))

# is_prime = True
# for i in range(2, int(number ** 0.5) + 1):
#     if number % i == 0:
#         is_prime = False
#         break

# ------------------------------------------------------

# 9. Write a program for break and continue statements
# for i in range(1, 11):
#     if i == 5:
#         break  # Exit the loop when i is 5
#     print(i)
# # The above code uses a for loop to print the numbers from 1 to 4.

# for i in range(1, 11):
#     if i == 5:
#         continue  # Skip the iteration when i is 5
#     print(i)

# ---------------------------------------------------------
# 10. Write a program for pass statement
for i in range(1, 11):
    if i == 5:
        pass
    print(i)
# # The above code uses a for loop to print the numbers from 1 to 10.
# # The code uses the pass statement to do nothing when i is equal to 5.
# # # The pass statement is used as a placeholder for future code.           