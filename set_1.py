#
# FILE: set_1.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Set**
#
# A set is a collection of unodered, finite sets of unique, immutable objects.
# A set literal is enclosed by a pair of brackets "{ }".
#
# Note: Set is "mutable", i.e. its value can be changed.
#
# Note: only immutable objects are allowed in a set.
#
# Note: There is also a "Frozen set" which is "immutable".

# Create an empty set
# Note: "{ }" represents an empty dictionary
d0 = set()

# Create a set of integers
d1 = {5, 6, 7, 8, 9}

# Create a set of floating points
d2 = {1.4, 0.4, 4.6e-2, 5.234e3, 0.1}

# Create a set of numbers
d3 = {1.2, 5, 0.65, 40, 1e0}

# Create a set of mixed objects
d4 = {1, 2.3, "1", "2.3", 45}

# Create a set of tupless (tuples are immutable)
d5 = { ("Nobita", "magenta"),
       ("Suneo", "green"),
       ("Gian", "brown"),
       ("Doraemon", "blue"),
       ("Shizuka", "pink"),
     }

# Create a set of mixed (immutable) objects
d6 = { (1, 2, 3), ("a", "b", "c"), 1, "Hello", 2, "world" }

# **Set membership**
#
# Set is usually used for testing membership.
#
# "in" and "not in" operators are used for testing membership.
#
# Use the built-in function "len()" to find number of objects in a set.


print("d0      => ", d0)
print("len(d0) => ", len(d0))
print("d1      => ", d1)
print("len(d1) => ", len(d1))
print("d2      => ", d2)
print("len(d2) => ", len(d2))
print("d3      => ", d3)
print("len(d3) => ", len(d3))
print("d4      => ", d4)
print("len(d4) => ", len(d4))
print()
print("1 in d0 => ", 1 in d0)
print("1 in d1 => ", 1 in d1)
print("1 in d2 => ", 1 in d2)
print("1 in d3 => ", 1 in d3)
print("1 in d4 => ", 1 in d4)
print()
print("'1' not in d0 => ", '1' not in d0)
print("'1' not in d1 => ", '1' not in d1)
print("'1' not in d2 => ", '1' not in d2)
print("'1' not in d3 => ", '1' not in d3)
print("'1' not in d4 => ", '1' not in d4)

# ===============================
# Answer the following questions.

# Q1. What is the value of len(d6) ?
# Ans:

# Q2. What is the value of (0.1 in d2) ?
# Ans:
