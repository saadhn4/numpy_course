import numpy as np

# 1. *****SLICING PRACTICE*****

# arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])

# print second row
# print(arr[1])

# print third column
# print(arr[:, 2])

# Print the first 3 rows and last 2 columns
# print(arr[0:3, 2:])

# Print every alternate row, but only the first 2 columns.
# print(arr[::2, 0:2])

# Print the middle 2x2 block.
# print(arr[1:3, 1:3])

# ***** 2. Arithmetic Practice*****

# 1. Scalar arithmetic
# arr = np.array([10, 20, 30, 40])

# print(arr + 5)
# print(arr - 4)
# print(arr * 3)
# print(arr / 2)
# print(arr**2)

# 2. Vectorized functions
# marks = np.array([45.6, 78.2, 89.9, 32.1])

# print(np.round(marks))
# print(np.ceil(marks))
# print(np.floor(marks))
# print(np.sqrt(marks))

# 3. Circle area
# radii = np.array([2, 4, 6, 8])
# print(np.pi * radii**2)

# 4. Element-wise arithmetic
# a = np.array([5, 10, 15])
# b = np.array([1, 2, 3])

# print(a + b)
# and other operations

# 5. Comparisons
# scores = np.array([35, 60, 75, 90, 100])

# print(scores == 100)
# print(scores >= 60)
# print(scores < 60)

# scores[scores < 60] = 0

# print(scores)

# *****3. Broadcasting practice*****

# a = np.array([1, 2, 3])
# print(a * 5)

# arr = np.array([[1, 2, 3], [4, 5, 6]])

# row = np.array([10, 20, 30])

# print(arr + row)

# arr = np.array([[1, 2, 3], [4, 5, 6]])

# col = np.array([[10], [20]])

# print(arr + col)

# a = np.ones((3, 4))
# b = np.ones((4,))
# print(a + b)

marks = np.array([[50, 60, 70], [80, 75, 90], [40, 55, 65]])

bonus = np.array([5, 10, 0])

print(marks.shape)
print(bonus.shape)
print(marks + bonus)
