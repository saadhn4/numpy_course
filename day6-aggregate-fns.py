import numpy as np

# Aggregate functions = summarize data and typically return a single value

array = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])

# adds all the elements 1+2+3+4...
# print(np.sum(array))

# print(np.mean(array))

# print(np.std(array))

# print(np.var(array))

# print(np.min(array))

# print(np.max(array))

# Returns the index of the minimum value
# print(np.argmin(array))

# Returns the index of the max value
# print(np.argmax(array))

# If axis is 0, we're applying this to all columns
# [ 7  9 11 13 15]
# print(np.sum(array, axis=0))

# axis 1 sums all the rows, so here every array inside the array
# [15 40]
# print(np.sum(array, axis=1))
