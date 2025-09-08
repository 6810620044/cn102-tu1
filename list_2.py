#
# FILE: list_2.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **List slicing (sublist)**
#
# For a list ss, ss[m:n] is a sublist of ss which includes:
#    all objects from index m to n but not object at index n
#
# Note:
#    - objects at index m must be to the left of the object at index n,
#      otherwise the sublist will be an empty list.
#    - default value of m is 0
#    - default value of n is len(ss)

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

print("a1      => ", a1)
print("len(a1) => ", len(a1))
print()
print("a1[0:0]   => ", a1[0:0])    # all objects from 0 to 0 (excluding 0)
print("a1[0:1]   => ", a1[0:1])    # all objects from 0 to 1 (excluding 1)
print("a1[0:2]   => ", a1[0:2])    # all objects from 0 to 2 (excluding 2)
print("a1[0:3]   => ", a1[0:3])    # all objects from 0 to 3 (excluding 3)
print("a1[0:4]   => ", a1[0:4])    # all objects from 0 to 4 (excluding 4)
print("a1[0:5]   => ", a1[0:5])    # all objects from 0 to 4 (excluding 4)
print()
print("a1[1:0]   => ", a1[1:0])    # all objects from 1 to 0 (excluding 0)
print("a1[1:1]   => ", a1[1:1])    # all objects from 1 to 1 (excluding 1)
print("a1[1:2]   => ", a1[1:2])    # all objects from 1 to 2 (excluding 2)
print("a1[1:3]   => ", a1[1:3])    # all objects from 1 to 3 (excluding 3)
print("a1[1:4]   => ", a1[1:4])    # all objects from 1 to 4 (excluding 4)
print()
print("a1[2:4]   => ", a1[2:4])    # all objects from 2 to 4 (excluding 4)
print("a1[4:2]   => ", a1[4:2])    # all objects from 4 to 2 (excluding 2)
print("a1[-4:-2] => ", a1[-4:-2])  # all objects from -3 to -1 (excluding -1)
print("a1[-2:-4] => ", a1[-2:-4])  # all objects from -1 to -3 (excluding -3)
print()
print("a1[:4]    => ", a1[:4])     # all objects from 0 to 4 (excluding 4)
print("a1[2:]    => ", a1[2:])     # all objects from 2 to last object
print("a1[:]     => ", a1[:])      # all objects


# ===============================
# Answer the following questions.

# Q1. What is the value of a2[3:5] ?
# Ans:

# Q2. What is the value of a2[-4:] ?
# Ans:

# Q3. What is the value of a3[:-4] ?
# Ans:

# Q4. What is the value of a4[-2:] ?
# Ans:

# Q5. (True of False) a1[:5] consists of the first 5 objects of a1 ?
# Ans:

# Q6. (True of False) a1[-5:] consists of the first 5 objects of a1 ?
# Ans:

