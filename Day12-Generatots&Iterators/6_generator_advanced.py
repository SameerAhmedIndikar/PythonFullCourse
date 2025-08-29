"""
6_generator_advanced.py

Advanced Generator Features in Python

This file explains advanced features of generators such as send(), throw(), and close(),
which allow interaction with generator execution.
"""

# Basic generator example with send()
def echo():
    print("Generator started")
    while True:
        received = yield
        print("Received:", received)

gen = echo()
print("Starting generator:")
next(gen)  # Prime the generator

print("Sending values to generator:")
gen.send("Hello")
gen.send("World")

# Using throw() to raise an exception inside the generator
def controlled_generator():
    try:
        yield "Start"
        yield "Running"
    except ValueError:
        print("ValueError caught inside generator")

gen2 = controlled_generator()
print("\nUsing throw() to raise exception inside generator:")
print(next(gen2))  # Start
print(next(gen2))  # Running
try:
    gen2.throw(ValueError)
except StopIteration:
    pass

# Using close() to stop the generator
def simple_gen():
    yield 1
    yield 2
    yield 3

gen3 = simple_gen()
print("\nUsing close() to stop generator:")
print(next(gen3))  # 1
gen3.close()
# next(gen3)  # This would raise StopIteration since generator is closed
