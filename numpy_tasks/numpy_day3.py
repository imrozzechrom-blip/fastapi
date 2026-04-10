import numpy as np


# arr = np.array([1,2,3,4,5,6,7,8,9,10], dtype="float32")
# print(arr.dtype)
# arr = arr.astype("int32")
# print(arr.dtype)

# arr = np.random.randint(50, 101, size=10)
# print(arr)

# import numpy as np

# a = np.array([1, 2, 3])
# b = np.array([10, 20, 30])
# # b = np.array([[10],
# #               [20],
# #               [30]])
# c = np.array([1, 1, 1])
# # result = a * b
# result = b - c
# print(result)


# Exercise 4 — Axis operations

# m = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])


# # Sum of each column

# print(m.sum(axis=0))

# # Sum of each row

# print(m.sum(axis=1))

# # Max of each row

# print(m.max(axis=1))

# # Mean of each column

# print(m.mean(axis=0))



# xercise 5 — Stacking

# x = np.array([1,2,3])
# y = np.array([4,5,6])

# Horizontal stack → [1 2 3 4 5 6]

# h= np.hstack((x,y))
# print(h)

# Vertical stack → shape (2,3)

# v = np.vstack((x, y))
# print(v)
# print(v.shape)

# Create a 2×3×2 stacked array (use np.stack)
# s = np.stack((x, y), axis=1)
# print(s)

# Exercise 6 — Splitting

# arr = np.arange(20)

# Split into 4 equal arrays

# print(arr)

# Split into 5 unequal arrays: [0–4], [5–9], [10–12], [13–17], [18–19]


# parts = np.split(arr, 4)
# print(parts)

# parts_unequal = np.split(arr, [5, 10, 13, 18])
# for p in parts_unequal:
#     print(p)

# Python sum
# x= sum([i*i for i in range(10_000_000)])
# print(x)
# NumPy sum

x= np.arange(10_000_000) ** 2
print(x)