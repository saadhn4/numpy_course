import numpy as np

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])

# ROW SELECTION

# array [start:end:step]

# [1 2 3 4]
# print(arr[0])

# even here ending is exclusive
# print(arr[0:3])

# [[ 1  2  3  4]
#  [ 9 10 11 12]]
# print(arr[0::2])

# COLUMN SELECTION

# print first column
# [ 1  5  9 13]
# print(arr[:, 0])

# print second column
# [ 2  6 10 14]
# print(arr[:, 1])

# prints last column
# print(arr[:, -1])

# prints first three columns
# print(arr[:, 0:3])

# skips first column; prints rest
# print(arr[:, 1:])

# prints first 2 columns of the first 2 rows
# print(arr[0:2, 0:2])

# prints last 2 columns of the first 2 rows
# print(arr[0:2, 2:])

# prints first 2 columns of the last 2 rows
# print(arr[2:, 0:2])

# prints last 2 columns of the last 2 rows
print(arr[2:, 2:])
