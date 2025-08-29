# 7_Random Sampling.py
# Random Sampling with NumPy

import numpy as np

# Setting random seed for reproducibility
np.random.seed(42)

# Generating random numbers
print("=== Generating Random Numbers ===")

# Random float between 0 and 1
random_float = np.random.random()
print("Random float between 0 and 1:", random_float)

# Random floats in a specific range
random_floats = np.random.random(5)
print("Array of 5 random floats between 0 and 1:", random_floats)

# Random integers
random_int = np.random.randint(1, 10)
print("Random integer between 1 and 10:", random_int)

# Array of random integers
random_ints = np.random.randint(1, 10, size=5)
print("Array of 5 random integers between 1 and 10:", random_ints)

# Random sampling from a distribution
print("\n=== Random Sampling from Distributions ===")

# Normal distribution
normal_samples = np.random.normal(0, 1, 10)  # mean=0, std=1
print("10 samples from normal distribution (mean=0, std=1):")
print(normal_samples)

# Normal distribution with different parameters
normal_samples2 = np.random.normal(5, 2, 10)  # mean=5, std=2
print("10 samples from normal distribution (mean=5, std=2):")
print(normal_samples2)

# Uniform distribution
uniform_samples = np.random.uniform(0, 10, 10)  # between 0 and 10
print("10 samples from uniform distribution (0 to 10):")
print(uniform_samples)

# Binomial distribution
binomial_samples = np.random.binomial(10, 0.5, 10)  # n=10, p=0.5
print("10 samples from binomial distribution (n=10, p=0.5):")
print(binomial_samples)

# Poisson distribution
poisson_samples = np.random.poisson(3, 10)  # lambda=3
print("10 samples from Poisson distribution (lambda=3):")
print(poisson_samples)

# Random permutations
print("\n=== Random Permutations ===")
arr = np.arange(10)
print("Original array:", arr)

# Shuffle the array in-place
np.random.shuffle(arr)
print("Shuffled array:", arr)

# Generate a random permutation
perm = np.random.permutation(10)
print("Random permutation of 0-9:", perm)

# Random choice
print("\n=== Random Choice ===")
arr = np.array([1, 2, 3, 4, 5])
print("Original array:", arr)

# Randomly select one element
choice = np.random.choice(arr)
print("Randomly selected element:", choice)

# Randomly select multiple elements
choices = np.random.choice(arr, size=3)
print("3 randomly selected elements:", choices)

# Randomly select with replacement
choices_replace = np.random.choice(arr, size=10, replace=True)
print("10 randomly selected elements (with replacement):", choices_replace)

# Randomly select without replacement
choices_no_replace = np.random.choice(arr, size=3, replace=False)
print("3 randomly selected elements (without replacement):", choices_no_replace)

# Random choice with custom probabilities
probabilities = [0.1, 0.2, 0.3, 0.2, 0.2]
weighted_choice = np.random.choice(arr, size=10, p=probabilities)
print("10 weighted random selections:", weighted_choice)

# Multivariate distributions
print("\n=== Multivariate Distributions ===")

# Multivariate normal distribution
mean = [0, 0]
cov = [[1, 0.5], [0.5, 1]]  # diagonal covariance
multivariate_samples = np.random.multivariate_normal(mean, cov, 10)
print("10 samples from multivariate normal distribution:")
print(multivariate_samples)

# Random sampling from arrays
print("\n=== Random Sampling from Arrays ===")
population = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("Population:", population)

# Random sample without replacement
sample = np.random.choice(population, size=5, replace=False)
print("Random sample of 5 elements (without replacement):", sample)

# Random sample with replacement
sample_with_replacement = np.random.choice(population, size=5, replace=True)
print("Random sample of 5 elements (with replacement):", sample_with_replacement)
