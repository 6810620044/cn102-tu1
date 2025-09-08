#
# FILE: tuple_4.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Overloaded operators for tuple**
#
# "+" operator - join 2 tuple (list concatenation)
# "*" operator - with an integer n, repeats the tuple n times


# Create an empty tuple
b0 = ()

# Create a tuple of integers
b1 = (5, 6, 7, 8, 9)

# Create a tuple of floating points
a2 = (1.4, 0.4, 4.6e-2, 5.234e3, 0.1)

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

# overloaded operators with tuple object
print("b1        => ", b1)
print("len       => ", len(b1))
print()
print("b1 + b1   => ", b1 + b1)   # concatenate b1 with b1 (create a new tuple)
print("b1 * 2    => ", b1 * 2)    # repeat b1 2 times (create a new tuple)
print("3  * b1   => ", 3 * b1)    # repeat b1 3 times (create a new tuple)
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of 2*(b3[:1] + b4[-1:]) ?
# Ans:

