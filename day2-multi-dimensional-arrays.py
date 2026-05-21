import numpy as np

# This is a 0 dimensional array
# array = np.array("A")
# print(array.ndim)

# 1d array
# array = np.array(["A", "B", "C"])
# print(array.ndim)

# 2d Array
# arr = np.array([["A", "B", "C"], ["D", "E", "F"]])
# print(arr.ndim)

arr = np.array(
    [
        [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]],
        [["J", "K", "L"], ["M", "N", "O"], ["P", "Q", "R"]],
        [["S", "T", "U"], ["V", "W", "X"], ["Y", "Z", "_"]],
    ]
)

# We get an error here cause array with y and z only has 2 elements, it should be consistent
# thus we added a placeholder of _
# 3
print(arr.ndim)
# (3,3,3)
print(arr.shape)

# Prints A
print(arr[0, 0, 0])
# Prints D
print(arr[0, 1, 0])

# printing DIE
word = arr[0, 1, 0] + arr[0, 2, 2] + arr[0, 1, 1]
print(word)

my_name = arr[2, 0, 0] + arr[0, 0, 0] + arr[0, 0, 0] + arr[0, 1, 0]
sameers_name = arr[2, 0, 0] + arr[0, 0, 0] + arr[1, 1, 0]
print(my_name)
print(sameers_name)
