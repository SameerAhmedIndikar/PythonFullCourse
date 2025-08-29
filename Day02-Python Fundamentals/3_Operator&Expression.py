# Operators and Expressions in Python
# Operators are special symbols that perform operations on variables and values
# Expressions are combinations of values, variables, and operators that evaluate to a value

# 1. Arithmetic Operators
print("=== ARITHMETIC OPERATORS ===")
a = 10
b = 3

print("a =", a, ", b =", b)
print("Addition (a + b):", a + b)          # 13
print("Subtraction (a - b):", a - b)       # 7
print("Multiplication (a * b):", a * b)    # 30
print("Division (a / b):", a / b)          # 3.333...
print("Floor Division (a // b):", a // b)  # 3
print("Modulus (a % b):", a % b)           # 1
print("Exponentiation (a ** b):", a ** b)  # 1000

# 2. Comparison Operators
print("\n=== COMPARISON OPERATORS ===")
x = 5
y = 8

print("x =", x, ", y =", y)
print("Equal (x == y):", x == y)          # False
print("Not Equal (x != y):", x != y)      # True
print("Greater Than (x > y):", x > y)     # False
print("Less Than (x < y):", x < y)        # True
print("Greater or Equal (x >= y):", x >= y) # False
print("Less or Equal (x <= y):", x <= y)  # True

# 3. Logical Operators
print("\n=== LOGICAL OPERATORS ===")
p = True
q = False

print("p =", p, ", q =", q)
print("AND (p and q):", p and q)          # False
print("OR (p or q):", p or q)             # True
print("NOT (not p):", not p)              # False

# 4. Assignment Operators
print("\n=== ASSIGNMENT OPERATORS ===")
num = 10
print("Initial num =", num)

num += 5  # num = num + 5
print("After num += 5:", num)  # 15

num -= 3  # num = num - 3
print("After num -= 3:", num)  # 12

num *= 2  # num = num * 2
print("After num *= 2:", num)  # 24

num /= 4  # num = num / 4
print("After num /= 4:", num)  # 6.0

# 5. Identity Operators
print("\n=== IDENTITY OPERATORS ===")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print("list1 is list2:", list1 is list2)      # False (different objects)
print("list1 is list3:", list1 is list3)      # True (same object)
print("list1 is not list2:", list1 is not list2) # True

# 6. Membership Operators
print("\n=== MEMBERSHIP OPERATORS ===")
fruits = ["apple", "banana", "cherry"]

print("'banana' in fruits:", "banana" in fruits)        # True
print("'orange' not in fruits:", "orange" not in fruits) # True

# 7. Bitwise Operators
print("\n=== BITWISE OPERATORS ===")
m = 5  # binary: 0101
n = 3  # binary: 0011

print("m =", m, "(binary:", bin(m)[2:], ")")
print("n =", n, "(binary:", bin(n)[2:], ")")
print("AND (m & n):", m & n, "(binary:", bin(m & n)[2:], ")")  # 1 (0001)
print("OR (m | n):", m | n, "(binary:", bin(m | n)[2:], ")")   # 7 (0111)
print("XOR (m ^ n):", m ^ n, "(binary:", bin(m ^ n)[2:], ")")  # 6 (0110)
print("NOT (~m):", ~m, "(binary:", bin(~m & 0b1111), ")")      # -6 (1010 in 2's complement)

# 8. Operator Precedence
print("\n=== OPERATOR PRECEDENCE ===")
result = 2 + 3 * 4  # Multiplication first: 3*4=12, then 2+12=14
print("2 + 3 * 4 =", result)

result = (2 + 3) * 4  # Parentheses first: 2+3=5, then 5*4=20
print("(2 + 3) * 4 =", result)

# Complex expression
result = 10 + 2 * 3 ** 2 - 8 / 4
# Order: 3**2=9, 2*9=18, 8/4=2, 10+18=28, 28-2=26
print("10 + 2 * 3 ** 2 - 8 / 4 =", result)

# 9. Expressions with Variables
print("\n=== EXPRESSIONS WITH VARIABLES ===")
length = 10
width = 5
area = length * width
perimeter = 2 * (length + width)

print(f"Rectangle: length={length}, width={width}")
print(f"Area: {area}")
print(f"Perimeter: {perimeter}")

# 10. String Expressions
print("\n=== STRING EXPRESSIONS ===")
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
greeting = "Hello, " + full_name + "!"

print(greeting)
print("Name length:", len(full_name))
print("First 3 letters:", full_name[:3])
