import numpy as np
# Step 1 — Generate Students Data
# Create marks for 50 students in 3 subjects: Range: 0 to 100 : math , science, english
np.random.seed(42)  # for consistency

marks = np.random.randint(0, 101, size=(50, 3))
# print(marks)
# 1[[ 51  92  14]
# 2 [ 71  60  20]
# 3 [ 82  86  74]
# 4 [ 74  87  99]
# 5 [ 23   2  21]
# 6 [ 52   1  87]
# 7 [ 29  37   1]
# 8 [ 63  59  20]
# 9 [ 32  75  57]
# 10 [ 21  88  48]
# 11 [ 90  58  41]
# 12 [ 91  59  79]
# 13 [ 14  61  61]
# 14 [ 46  61  50]
# 15 [ 54  63   2]
# 16 [100  50   6]
# 17 [ 20  72  38]
# 18 [ 17   3  88]
# 19 [ 59  13   8]
# 20 [ 89  52   1]
# 21 [ 83  91  59]
# 22 [ 70  43   7]
# 23 [ 46  34  77]
# 24 [ 80  35  49]
# 25 [  3   1   5]
# 26 [ 53   3  53]
# 27 [ 92  62  17]
# 28 [ 89  43  33]
# 29 [ 73  61  99]
# 30 [ 13  94  47]
# 31 [ 14  71  77]
# 32 [ 86  61  39]
# 33 [ 84  79  81]
# 34 [ 52  23  25]
# 35 [ 88  59  40]
# 36 [ 28  14  44]
# 37 [ 64  88  70]
# 38 [  8  87   0]
# 39 [  7  87  62]
# 40 [ 10  80   7]
# 41 [ 34  34  32]
# 42 [  4  40  27]
# 43 [  6  72  71]
# 44 [ 11  33  32]
# 45 [ 47  22  61]
# 46 [ 87  36  98]
# 47 [ 43  85  90]
# 48 [ 34  64  98]
# 49 [100  46  77]
# 50 [  2   0   4]]


# Step 2 — Basic Indexing & Slicing
# 1. Get marks of the first student
# print(marks[0])


# 2. Get all Math marks (column 0)
# print(marks[:,0])
# [ 51  71  82  74  23  52  29  63  32  21  90  91  14  46  54 100  20  17
#   59  89  83  70  46  80   3  53  92  89  73  13  14  86  84  52  88  28
#   64   8   7  10  34   4   6  11  47  87  43  34 100   2]

# 3. Get marks of students 10 to 20
# print(marks[9:20])


# Step 3 — Vectorized Operations
# Add 5 grace marks to all students
# marks_bonus = marks + 5
# print(marks_bonus)


# Multiply English marks by 1.1 (10% boost)
# english_marks_boosted = marks.copy()
# english_marks_boosted[:,2] = (english_marks_boosted[:,2] * 1.1).astype("int")
# print(english_marks_boosted)



# Step 4 — Statistical Analysis
# 1. Mean marks per subject

# mean_marks = marks.mean(axis=0)
# print(mean_marks)

# 2. Highest marks per subject
# highest_per_subject = marks.max(axis=0)
# print(highest_per_subject)

# 3. Lowest marks per subject
# lowest_per_subject = marks.min(axis=0)
# print(lowest_per_subject)

# 4. Standard deviation per subject
# std = marks.std(axis=0)
# print(std)

# Step 5 — Boolean Filtering
# 1. Get all students who passed all subjects (>= 40)

# all_passed = marks.copy()
# all_passed = all_passed[(all_passed>=40).all(axis=1)]
# print(all_passed)


# 2. Get all students who scored 90+ in Math

# math_toppers = marks.copy()
# math_toppers = math_toppers[(math_toppers[:,2]>=90)]
# print(math_toppers)

# =======================================
# =======================================
# =======================================
# =======================================

# 3. Get all students with total marks > 200

# np.random.seed(42)

# marks = np.random.randint(0, 101, size=(50, 3))

# # student_ids = np.arange(51, 101)

# nums = np.arange(51, 101)
# student_ids = np.char.add("ST", nums.astype(str))
# # print(student_ids)

# total = marks.sum(axis=1)

# # Filter marks where total > 200
# high_total_marks = marks[total > 200]

# # Filter student ids for the same rows
# high_total_students = student_ids[total > 200]

# print("Student IDs:", high_total_students)
# print("Marks:\n", high_total_marks)


# import pandas as pd

# df = pd.DataFrame(marks, columns=["Math", "Science", "English"])
# df["StudentID"] = student_ids

# high_total_df = df[df[["Math", "Science", "English"]].sum(axis=1) > 200]

# print(high_total_df)


# =======================================
# =======================================
# =======================================
# =======================================



# reshaped = marks.reshape(50, 3, 1)
# print(reshaped)


top, bottom = np.split(marks, 2)

print(top)
print("======================================================")
print(bottom)