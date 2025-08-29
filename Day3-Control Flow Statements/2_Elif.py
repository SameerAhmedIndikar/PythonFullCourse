# if-elif-else ladder
# The code checks the temperature and prints whether it is freezing, cold, cool, warm, hot, or scorching.
# The code uses if, elif, and else statements to check the conditions.
temperature = int(input("Enter the temperature: "))


if temperature < 0:
    print("It's freezing🥶!")

elif temperature >= 0 and temperature < 10:
    print("It's cold😷!") 

elif temperature >= 10 and temperature < 20:
    print("It's cool😎!")

elif temperature >= 20 and temperature < 30:
    print("It's warm😓!")

elif temperature >= 30 and temperature < 40:
    print("It's hot😨!")

else:
    print("It's scorching🥵!")



# The above code checks the temperature and prints whether it is freezing, cold, cool, warm, hot, or scorching.
# The code uses if, elif, and else statements to check the conditions.  
# The code also uses the input() function to get the temperature from the user.
# The code uses the print() function to display the output.
# The code uses the int() function to convert the input to an integer.
# The code uses the comparison operators (<) to check the conditions.   