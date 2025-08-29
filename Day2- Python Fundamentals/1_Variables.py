# Variables in Python
# Variables are used to store data in memory
# Variables are created when you assign a value to them
# Variables can be of different types: int, float, str, list, tuple, dict, set, bool
# Variables can be reassigned to different types
# Variables can be used in expressions and operations

a = 5 # int
b = 3.14 # float
c = "Hello, World!" # str 

d = [1, 2, 3, 4, 5] # list
e = (1, 2, 3) # tuple
f = {"name": "Alice", "age": 25} # dict
g = {1, 2, 3} # set
h = True # bool
i = None # NoneType 

# Variables can be printed using the print() function
print(a) # 5   
print(b) # 3.14
print(c) # Hello, World!
print(d) # [1, 2, 3, 4, 5]
print(e) # (1, 2, 3)
print(f) # {'name': 'Alice', 'age': 25} 
print(g) # {1, 2, 3}
print(h) # True
print(i) # None 

# Variables can be used in expressions and operations
print(a + b) # 8.14
print(a * b) # 15.700000000000001
print(c + " How are you?") # Hello, World! How are you?
print(d[0]) # 1
print(e[1]) # 2
print(f["name"]) # Alice
print(1 in g) # True
print(h and False) # False
print(i is None) # True
print(type(a)) # <class 'int'>
print(type(b)) # <class 'float'>
print(type(c)) # <class 'str'>
print(type(d)) # <class 'list'>
print(type(e)) # <class 'tuple'>
print(type(f)) # <class 'dict'>

print(type(g)) # <class 'set'>
print(type(h)) # <class 'bool'>
print(type(i)) # <class 'NoneType'>




# Variables can be reassigned to different types
a = "Hello" # str
b = [1, 2, 3] # list
c = 3.14 # float
d = 5 # int
e = {"name": "Bob"} # dict
f = {1, 2, 3} # set
g = False # bool
h = None # NoneType
i = (1, 2, 3) # tuple


# Local variables vs Global variables
# Local variables are defined within a function and can only be accessed within that function.
# Global variables are defined outside of any function and can be accessed from anywhere in the code.

College = "ABC University" # Global variable

def classroom101():
    Classroom = "101" # Local variable
    print("Classroom:", Classroom)
    print("College:", College) # Accessing global variable
    # print("Classroom:", Classroom) # This will cause an error if uncommented          

classroom101()
print("College:", College) # Accessing global variable  
print("Classroom:", Classroom) # This will cause an error if uncommented