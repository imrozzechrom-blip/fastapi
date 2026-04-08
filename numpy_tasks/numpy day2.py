import numpy as np


# 1. Data Types (dtype)
# Check dtype
# arr = np.array([1, 2, 3])
# print(arr.dtype)

# Create with custom dtype
# arr = np.array([1, 2, 3], dtype="float32")
# print(arr.dtype)

# Convert dtype
# arr = arr.astype("float64")
# print(arr.dtype)

# 2. NumPy Random Module

# print(np.random.rand(5))       # 5 random floats 0–1 :- Generates 5 random floats between 0 and 1 (uniform distribution).
# print(np.random.randn(5))       # normal distribution :- Generates 5 random values from a normal distribution (bell curve).
# print(np.random.randint(1, 10, size=5))   # ints 1–9 :- Generates 5 random integers from 1 to 9.
# print(np.random.randint(1, 100, (3, 3))) # Generates a 3×3 matrix of random integers from 1 to 99.

# np.random.seed(42) # Sets the random seed so results become repeatable.
# print(np.random.rand(3))




# 3. Broadcasting

# Broadcasting lets NumPy apply operations between arrays of different shapes.

# Example: add constant
# arr = np.array([10, 20, 30])
# print(arr + 5)    # [15 25 35]

# 2D + 1D example
# m = np.array([[1,2,3],[4,5,6]])
# v = np.array([10,10,10])

# print(m + v)

# Output:

# [[11 12 13]
#  [14 15 16]]
# Why useful?

# Avoid loops → faster backend processing.



# 4. Axis Parameter (VERY IMPORTANT)

# we use axis when calculating rows vs columns.

# m = np.array([
#     [1, 2, 3],
#     [4, 5, 6]
# ])

# Sum of each column
# print(m.sum(axis=0))   # [5 7 9]

# Sum of each row
# print(m.sum(axis=1))   # [6 15]


# Axis refers to:

# axis=0 → down the rows (column-wise)
# axis=1 → across columns (row-wise)



# 5. Stacking & Splitting Arrays

# Useful when preparing data for models, CSV exports, logs, etc.
# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# # Horizontal stack
# print(np.hstack([a, b]))
# # Vertical stack
# print(np.vstack([a, b]))


# Split array
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# print(np.split(arr, 3))      # split into 3 equal parts [array([1, 2, 3]), array([4, 5, 6]), array([7, 8, 9])]

# a,b,c = np.split(arr, 3)

# print(a)

# 6. Useful Intermediate-Level Functions

# Unique values

# print(np.unique([1,2,2,3,3,3]))


# Sort array
# arr = np.array([1, 2, 3, 42 ,45 ,4,875 , 45,4, 574,54 ,63,54, 4, 5, 6, 7, 8, 9])
# print(np.sort(arr))

# Clip values to a range
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 21])
# print(np.clip(arr, 0, 5)) # [1 2 3 4 5 5 5 5 5 5]



# Where (conditional)
# arr = np.array([1, 2, 13, 44, 5, 56, 7, 18, 9, 21])
# print(np.where(arr > 10, "HIGH", "LOW")) #['LOW' 'LOW' 'HIGH' 'HIGH' 'LOW' 'HIGH' 'LOW' 'HIGH' 'LOW' 'HIGH']




# arr = np.array([1.5, 2.3, 3.7])
# print(arr.dtype)

# arr = arr.astype("int32")
# print(arr.dtype)


# np.random.seed(50)

# arr = np.random.randint(50,100, (4,4))
# print(arr)

# np.random.seed(7)
# num = np.random.rand()
# print(num)