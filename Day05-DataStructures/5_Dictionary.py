# Dictionary in python is an unordered collection of key-value pairs.
# It is mutable, meaning it can be changed after it is created.
# It is a collection which is ordered and changeable. Allows duplicate members.

# Generate a dict for employee name with id

# 📘 Sample Dictionary
d = {
    'name': 'Sameer',
    'age': 25,
    'city': 'Bangalore'
}

# 🔹 get(key)
print(d.get('age'))        # ✅ 25
print(d.get('pincode'))     # ✅ None (key doesn't exist)

# 🔹 keys()
print(d.keys())            # ✅ dict_keys(['name', 'age', 'city'])

# 🔹 values()
print(d.values())          # ✅ dict_values(['Sameer', 25, 'Bangalore'])

# 🔹 items()
print(d.items())           # ✅ dict_items([('name', 'Sameer'), ('age', 25), ('city', 'Bangalore')])

# 🔹 update(dict2)
d.update({'city': 'Pune'}) # Updates 'city'
print(d)                   # ✅ {'name': 'Sameer', 'age': 25, 'city': 'Pune'}

# 🔹 pop(key)
d.pop('name')              # Removes 'name'
print(d)                   # ✅ {'age': 25, 'city': 'Pune'}

# 🔹 popitem()
d.popitem()                # Removes last inserted ('city': 'Pune')
print(d)                   # ✅ {'age': 25}

# 🔹 clear()
d.clear()                  # Empties the dictionary
print(d)                   # ✅ {}

# 🔹 copy()
d1 = {'lang': 'Python', 'level': 'Advanced'}
new_d = d1.copy()
print(new_d)               # ✅ {'lang': 'Python', 'level': 'Advanced'}

# 🔹 setdefault(k, v)
d2 = {'framework': 'Django'}
d2.setdefault('version', '4.0')   # Adds key if not present
print(d2)                         # ✅ {'framework': 'Django', 'version': '4.0'}
