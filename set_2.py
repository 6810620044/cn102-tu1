#
# FILE: set_2.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Set methods**
#
# Methods are functions associated with objects/classes.

# Note: Since set is "mutable",
#       operation on set does change the orginal set.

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

# Create a set of tuples (tuples are immutable)
d5 = { ("Nobita", "magenta"),
       ("Suneo", "green"),
       ("Gian", "brown"),
       ("Doraemon", "blue"),
       ("Shizuka", "pink"),
     }

# Create a set of mixed (immutable) objects
d6 = { (1, 2, 3), ("a", "b", "c"), 1, "Hello", 2, "world" }


# some set object's methods
print("d1        => ", d1)
print("len       => ", len(d1))
print("d3        => ", d3);
print("len       => ", len(d3))
print()
print('d1.difference(d3)   => ', d1.difference(d3))   # return a new set: d1 - d3
print('d1.intersection(d3) => ', d1.intersection(d3)) # return a new set: d1 intersect d3
print('d1.union(d3)        => ', d1.union(d3))        # return a new set: d1 union d3
print('d1.issubset(d3)     => ', d1.issubset(d3))     # is d1 a subset of d3 ?
print('d1.issuperset(d3)   => ', d1.issuperset(d3))   # is d1 a superset of d3 ?
d1.add(1)                                             # add value 1 to set d1
print('d1.add(1)           => ', d1)
d1.discard(8)                                         # remove 8 from set d1
print('d1.discard(8)       => ', d1)
d1.remove(6)
print('d1.remove(6)        => ', d1)  # remove existing member (6) from d1
d1.update(d3)
print('d1.update(d3)       => ', d1)  # update d1 with the result of d1 union d3
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of d4.difference(d6) ?
# Ans:

