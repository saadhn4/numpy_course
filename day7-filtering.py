import numpy as np

# Filtering is the process of selecting elements from an array that match a given condition

ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65], [39, 22, 15, 99, 18, 19, 20, 21]])

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 65)]
seniors = ages[ages >= 65]
evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]

# use where function if you need to preserve the original shape of the array (so here it returns a 2d array)

# 3 arguments - condition, array_name, replacing value for the ones being filtered (anything less than 18 becomes 0)
bigs = np.where(ages >= 18, ages, 0)
print(bigs)
