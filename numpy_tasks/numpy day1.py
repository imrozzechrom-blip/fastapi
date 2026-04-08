import numpy as np


# Exercise 1 — Create Arrays

# array = np.array([2,4,6,8,10])
# print(array)

# print(type(array))

# array = np.arange(1,21)
# print(array)

# array = np.arange(1,7).reshape(2,3)
# print(array)

# Exercise 2 — Indexing & Slicing

# arr = np.array([10, 20, 30, 40, 50, 60])
# print(arr[0])
# print(arr[-2:])
# print(arr[1:4])
# print(arr[::2])
# print(arr[::3])

# Exercise 3 — Vectorization Practice

# nums = np.array([1, 2, 3, 4])

# nums = nums*5
# print(nums)

# nums = nums+10
# print(nums)

# nums = nums**2
# print(nums)

# num2 = nums * nums
# print(num2)

# Exercise 4 — Basic Math Functions

# arr = np.array([3, 6, 9, 12, 15])

# Sum
# res = np.sum(arr)

# Mean
# res = np.mean(arr)

# Min
# res = np.min(arr)

# Max
# res = np.max(arr)

# Standard deviation
# res = np.std(arr)

# Square root of each number
# res = np.sqrt(arr)

# print(res)


# Exercise 5 — Reshape

# nums = np.arange(1, 13)  # 1 to 12

# Reshape into shape (3, 4)
# nums = nums.reshape(3,4)
# print(nums)

# Reshape into shape (2, 6)
# nums = nums.reshape(2,6)
# print(nums)

# Try reshaping into (5, 5) — why does it fail?
# nums = nums.reshape(5,5) #ValueError: cannot reshape array of size 12 into shape (5,5)
# print(nums)


# Exercise 6 — 2D Array Indexing

# m = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])

# print(m[1,1])
# print(m[1])
# print(m[:,0])
# print(m[0:2, 1:3]) # [row_slice, col_slice]



# Exercise 7 — Boolean Filtering

# arr = np.array([5, 10, 15, 20, 25, 30])
# Get all values > 15
# res = arr[arr > 15]
# print(res)

# Get all even numbers
# res = arr[arr % 2 == 0]
# print(res)


# Get values between 10 and 25
# res = arr[(arr >= 10) & (arr <= 25)]
# print(res)


# Exercise 8 — Practical Task (very useful for backend devs)

marks = np.array([78, 55, 90, 66, 89, 45])

# Convert marks to percentages out of 100 (they already are).
# percentage = marks / 100 * 100
# print(percentage)

# Add 5 bonus points to all students.
# bonus = marks +5
# print(bonus)

# # highest score
# print(np.max(bonus))
# # lowest score
# print(np.min(bonus))
# # average score
# print(np.mean(bonus))
# # Get all passing students (>= 60).
# print(bonus[bonus>=60])

# Exercise 9 — Create a 3×3 "identity matrix" :- (A square matrix with 1s on the diagonal and 0s everywhere else — very important in linear algebra.)

# arr = np.eye(3)
# print(arr)


# Exercise 10 — Combine Arrays

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# Concatenate them
# print(np.concatenate([a,b]))

# Stack them vertically → shape (2,3)
# print(np.vstack([a,b]))

# Stack them horizontally → shape (1,6)
# print(np.hstack([a,b]))





