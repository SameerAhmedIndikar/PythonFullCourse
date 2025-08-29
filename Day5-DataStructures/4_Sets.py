# Sets in python
# A set is an unordered collection of unique elements.
# Sets are mutable, meaning they can be changed after creation.
# Sets are used to store multiple items in a single variable.
# Sets are useful for removing duplicates from a list.
# Sets are also useful for performing mathematical set operations like union, intersection, and difference.
# Sets are created using the set() function or the {} syntax.
# Sets are iterable, meaning they can be looped over in a for loop.


# Let’s take two sets:
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
# We can use the union() method to get the union of the two sets.
print(A.union(B))  # Output: {1, 2, 3, 4,5,6,7,8}
# We can use the intersection() method to get the intersection of the two sets.
print(A.intersection(B))  # Output: {4, 5}
# We can use the difference() method to get the difference of the two sets.
print(A.difference(B))  # Output: {1, 2, 3}
# We can use the symmetric_difference() method to get the symmetric difference of the two sets.
print(A.symmetric_difference(B))  # Output: {1, 2, 3,
# We can use the add() method to add an element to a set.

A.add(9)
print(A)  # Output: {1, 2, 3, 4,...
# We can use the remove() method to remove an element from a set.
A.remove(1)
print(A)  # Output: {2, 3, 4, 5,...

print({4, 5}.issubset(B))   # Output: True
print(A.issubset(B))        # Output: False


print(A.issuperset({1, 2}))  # Output: True
print(B.issuperset(A))       # Output: False
