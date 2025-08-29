# closure_use_case.py
# Practical use case of closures: Data hiding and factory functions

def make_multiplier_of(n):
    # This outer function creates a multiplier function that multiplies by n
    def multiplier(x):
        return x * n
    return multiplier

# Usage
times3 = make_multiplier_of(3)
times5 = make_multiplier_of(5)

print(times3(10))  # Output: 30
print(times5(10))  # Output: 50
