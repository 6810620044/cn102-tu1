#
# FILE: list_4.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Overloaded operators for list**
#
# "+" operator - join 2 list (list concatenation)
# "*" operator - with an integer n, repeats the list n times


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

# overloaded operators with list object
print("a1        => ", a1)
print("len       => ", len(a1))
print()
print("a1 + a1   => ", a1 + a1)   # concatenate a1 with a1
print("a1 * 2    => ", a1 * 2)    # repeat a1 2 times
print("3  * a1   => ", 3 * a1)    # repeat a1 3 times
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of 2*(a3[:1] + a4[-1:]) ?
# Ans:

