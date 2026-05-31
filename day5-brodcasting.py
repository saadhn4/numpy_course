import numpy as np

# Brodcasting allows numpy to perform operations on arrays
# with different shapes by virtually expanding dimensions
# so they match the larger array's shape

# Dimensions have the same size
# OR
# One of the dimensions have a size of 1

# arr1 = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])
# arr2 = np.array([[1, 2], [2, 3], [3, 4], [4, 5]])

# print(arr1.shape)
# print(arr2.shape)

# print(arr1 * arr2)

arr1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])

arr2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])

# From what i understand in these 2d arrays, if its a single bracket with all the elements then its only 1 row. However array 2 is a 2d array with 10 rows and a single column

print(arr1.shape)
print(arr2.shape)

print(arr1 * arr2)
