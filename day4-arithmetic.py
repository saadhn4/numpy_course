import numpy as np

# 1. Scalar arithmetic

# arr = np.array([1, 2, 3])

# [2 3 4]
# print(arr + 1)

# [-1  0  1]
# print(arr - 2)

# [3 6 9]
# print(arr * 3)

# [0.25 0.5 0.75]
# print(arr / 4)

# [1 4 9]
# print(arr**2)

# 2. Vectorized math funcs

# arr = np.array([1.01, 2.5, 3.99])

# This prints the square root of our arrays elements
# print(np.sqrt(arr))

# [1. 2. 4.]
# print(np.round(arr))

# round down [1. 2. 3.]
# print(np.floor(arr))

# round up [2. 3. 4.]
# print(np.ceil(arr))

# print(np.pi)

# Excercise with vectorized math fns
# radii = np.array([1, 2, 3])

# print(np.pi * radii**2)

# 3. Element wise arithmetic

# arr1 = np.array([1, 2, 3])
# arr2 = np.array([4, 5, 6])

# [5 7 9]
# print(arr1 + arr2)
# print(arr1 - arr2)
# print(arr1 * arr2)
# print(arr1 / arr2)
# print(arr1**arr2)

# 4. Comparison operators
scores = np.array([91, 55, 100, 73, 82, 64])

# [False False  True False False False]
print(scores == 100)

print(scores >= 60)

# Any element that is less than 60 automatically becomes 0
scores[scores < 60] = 0

print(scores)
