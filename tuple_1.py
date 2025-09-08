#
# FILE: tuple_1.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Tuple**
#
# A tuple is a data object whose value is a sequence of object(s), similar to list.
# A tuple literal has items separated with at leat one comma,
#    with optional enclosing paraentheses "( )".
#
# Note: Tuple is "immutable", i.e. once created, its value cannot be changed.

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
b6 = ( (1, 2, 3), ("a", "b", "c"), 1, "Hello", 2, "world" )

# Create a siggle object in a tuple, a comma "," is required.
b7 = (1,)

# **Tuple index**
#
# For a tuple of length n (the tuple has n objects):
#   Positive index is in the range [0, n-1] and starts from leftmost object.
#   Negative index is in the range [-n, -1] and starts from rightmost object.
# Use the built-in function "len()" to find number of objects in a tuple.

print("b0      => ", b0)
print("len(b0) => ", len(b0))
print("b1      => ", b1)
print("len(b1) => ", len(b1))
print("b2      => ", b2)
print("len(b2) => ", len(b2))
print("b3      => ", b3)
print("len(b3) => ", len(b3))
print("b4      => ", b4)
print("len(b4) => ", len(b4))
print()
print("b1[0]   => ", b1[0])
print("b1[1]   => ", b1[1])
print("b1[2]   => ", b1[2])
print("b1[3]   => ", b1[3])
print("b1[4]   => ", b1[4])
#print("b1[5]   => ", b1[5])   ## IndexError : tuple index out of range
print()
print("b1[-1]  => ", b1[-1])
print("b1[-2]  => ", b1[-2])
print("b1[-3]  => ", b1[-3])
print("b1[-4]  => ", b1[-4])
print("b1[-5]  => ", b1[-5])
print()

# index for tuple of tuples
print("b5      => ", b5)
print("len(b5) => ", len(b5))
print()
print("b5[0]   => ", b5[0])
print("b5[-4]  => ", b5[-4])
print()
print("b5[0][0]  => ", b5[0][0])
print("b5[-4][0] => ", b5[-4][0])
print()
print("b5[0][1]  => ", b5[0][1])
print("b5[-4][1] => ", b5[-4][1])
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of b2[2] ?
# Ans:

# Q2. What is the value of b2[-4] ?
# Ans:

# Q3. What is the value of b3[3] ?
# Ans:

# Q4. What is the value of b4[-1] ?
# Ans:

# Q5. What is the value of b5[-5][-2] ?
# Ans:

