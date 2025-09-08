#
# FILE: list_1.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **List**
#
# A list is a data object whose value is a sequence of object(s).
# A list literal is enclosed by a pair of brackets "[ ]".
#
# Note: List is "mutable", i.e. its value can be changed.

# Create an empty list
a0 = []

# Create a list of integers
a1 = [5, 6, 7, 8, 9]

# Create a list of floating points
a2 = [1.4, 0.4, 4.6e-2, 5.234e3, 0.1]

# Create a list of numbers
a3 = [1.2, 5, 0.65, 40, 1e6]

# Create a list of mixed objects
a4 = [1, 2.3, "1", "2.3", 45]

# Create a list of lists
a5 = [ ["Nobita", "magenta"],
       ["Suneo", "green"],
       ["Gian", "brown"],
       ["Doraemon", "blue"],
       ["Shizuka", "pink"]
     ]

# Create a list of mixed objects
a6 = [ [1, 2, 3], ["a", "b", "c"], 1, "Hello", 2, "world" ]

# **List index**
#
# For a list of length n (the list has n objects):
#   Positive index is in the range [0, n-1] and starts from leftmost object.
#   Negative index is in the range [-n, -1] and starts from rightmost object.
# Use the built-in function "len()" to find number of objects in a list.

print("a0      => ", a0)
print("len(a0) => ", len(a0))
print("a1      => ", a1)
print("len(a1) => ", len(a1))
print("a2      => ", a2)
print("len(a2) => ", len(a2))
print("a3      => ", a3)
print("len(a3) => ", len(a3))
print("a4      => ", a4)
print("len(a4) => ", len(a4))
print()
print("a1[0]   => ", a1[0])
print("a1[1]   => ", a1[1])
print("a1[2]   => ", a1[2])
print("a1[3]   => ", a1[3])
print("a1[4]   => ", a1[4])
#print("a1[5]   => ", a1[5])   ## IndexError : list index out of range
print()
print("a1[-1]  => ", a1[-1])
print("a1[-2]  => ", a1[-2])
print("a1[-3]  => ", a1[-3])
print("a1[-4]  => ", a1[-4])
print("a1[-5]  => ", a1[-5])
print()

# index for list of lists
print("a5      => ", a5)
print("len(a5) => ", len(a5))
print()
print("a5[0]   => ", a5[0])
print("a5[-4]  => ", a5[-4])
print()
print("a5[0][0]  => ", a5[0][0])
print("a5[-4][0] => ", a5[-4][0])
print()
print("a5[0][1]  => ", a5[0][1])
print("a5[-4][1] => ", a5[-4][1])
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of a2[2] ?
# Ans:

# Q2. What is the value of a2[-4] ?
# Ans:

# Q3. What is the value of a3[3] ?
# Ans:

# Q4. What is the value of a4[-1] ?
# Ans:

# Q5. What is the value of a5[-2][-2] ?
# Ans:

