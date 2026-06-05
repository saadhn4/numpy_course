import numpy as np

# if you set a seed here it generates the same numbers in the code below (like a minecraft seed)
# rng = np.random.default_rng(seed=1)

# generates 3 random numbers between 1-6 (7 is exclusive)
# print(rng.integers(low=1, high=7, size=3))

# generates random numbers between 1-6 into 3 rows and 2 columns 2d array
# print(rng.integers(low=1, high=7, size=(3, 2)))

# floating point numbers

# random float number between 0 and 1
# np.random.seed(seed=1)
# print(np.random.uniform())
# print(np.random.uniform(low=-1, high=1))
# print(np.random.uniform(low=-1, high=1, size=(3, 2)))

# shuffle an array
rng = np.random.default_rng()
# array = np.array([1, 2, 3, 4, 5])
# rng.shuffle(array)
# print(array)

# random choice
array = np.array([1, 2, 3, 4, 5])
# element = rng.choice(array)
# print(element)
elements = rng.choice(array, size=(2, 2))
print(elements)
