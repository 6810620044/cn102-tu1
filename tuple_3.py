#
# FILE: tuple_3.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Tuple methods**
#
# Methods are functions associated with objects/classes.

# Note: Since tuple is "immutable",
#       operation on tuple does not change the orginal tuple,
#       if any, return a new tuple for the result of the method.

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

# tuple object's methods
print("b1        => ", b1)
print("len       => ", len(b1))
print()
n7 = b1.count(7)                  # count all objects with value 7 in the tuple
print('b1.count(7)   => ', n7)
n9 = b1.index(9)                  # index of the first obejct with value 9
print('b1.index(9)   => ', n9)
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of b4.index(1) ?
# Ans:

# Q2. What is the value of b4.index("1") ?
# Ans:

# Q3. What is the value of b4.count(1) ?
# Ans:

# Q4. What is the value of b4.count("1") ?
# Ans:

