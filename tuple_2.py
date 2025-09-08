#
# FILE: tuple_2.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Tuple slicing (subtuple)**
#
# For a tuple ss, ss[m:n] is a subtuple of ss which includes:
#    all objects from index m to n but not object at index n
#
# Note:
#    - objects at index m must be to the left of the object at index n,
#      otherwise the subtuple will be an empty tuple.
#    - default value of m is 0
#    - default value of n is len(ss)

# Create an empty tuple
b0 = ()

# Create a tuple of integers
b1 = (5, 6, 7, 8, 9)

# Create a tuple of floating points
b2 = (1.4, 0.4, 4.6e-2, 5.234e3, 0.1)

# Create a tuple of numbers
b3 = (1.2, 5, 0.65, 40, 1e6)

# Create a tuple of mixed objects
b4 = (1, 2.3, "1", "2.3", 45)

# Create a tuple of tuples
b5 = ( ("Nobita", "magenta"),
       ("Suneo", "green"),
       ("Gian", "brown"),
       ("Doraemon", "blue"),
       ("Shizuka", "pink")
     )

# Create a tuple of mixed objects
b6 = ( (1, 2, 3), ("a", "b", "c"), 1, "Hello", 2, "world"  )

# Create a siggle object in a tuple, a comma "," is required.
b7 = (1,)

# **Tuple index**
#
# For a tuple of length n (the list has n objects):
#   Positive index is in the range [0, n-1] and starts from leftmost object.
#   Negative index is in the range [-n, -1] and starts from rightmost object.
# Use the built-in function "len()" to find number of objects in a tuple.

print("b1      => ", b1)
print("len(b1) => ", len(b1))
print()
print("b1[0:0]   => ", b1[0:0])    # all objects from 0 to 0 (excluding 0)
print("b1[0:1]   => ", b1[0:1])    # all objects from 0 to 1 (excluding 1)
print("b1[0:2]   => ", b1[0:2])    # all objects from 0 to 2 (excluding 2)
print("b1[0:3]   => ", b1[0:3])    # all objects from 0 to 3 (excluding 3)
print("b1[0:4]   => ", b1[0:4])    # all objects from 0 to 4 (excluding 4)
print("b1[0:5]   => ", b1[0:5])    # all objects from 0 to 4 (excluding 4)
print()
print("b1[1:0]   => ", b1[1:0])    # all objects from 1 to 0 (excluding 0)
print("b1[1:1]   => ", b1[1:1])    # all objects from 1 to 1 (excluding 1)
print("b1[1:2]   => ", b1[1:2])    # all objects from 1 to 2 (excluding 2)
print("b1[1:3]   => ", b1[1:3])    # all objects from 1 to 3 (excluding 3)
print("b1[1:4]   => ", b1[1:4])    # all objects from 1 to 4 (excluding 4)
print()
print("b1[2:4]   => ", b1[2:4])    # all objects from 2 to 4 (excluding 4)
print("b1[4:2]   => ", b1[4:2])    # all objects from 4 to 2 (excluding 2)
print("b1[-4:-2] => ", b1[-4:-2])  # all objects from -3 to -1 (excluding -1)
print("b1[-2:-4] => ", b1[-2:-4])  # all objects from -1 to -3 (excluding -3)
print()
print("b1[:4]    => ", b1[:4])     # all objects from 0 to 4 (excluding 4)
print("b1[2:]    => ", b1[2:])     # all objects from 2 to last object
print("b1[:]     => ", b1[:])      # all objects


# ===============================
# Answer the following questions.

# Q1. What is the value of b2[3:5] ?
# Ans:

# Q2. What is the value of b2[-4:] ?
# Ans:

# Q3. What is the value of b3[:-4] ?
# Ans:

# Q4. What is the value of b4[-2:] ?
# Ans:

# Q5. (True of False) b1[:5] consists of the first 5 objects of b1 ?
# Ans:

# Q6. (True of False) b1[-5:] consists of the first 5 objects of b1 ?
# Ans:

