#
# FILE: list_3.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **List methods**
#
# Methods are functions associated with objects/classes.

# Note: Since list is "mutable",
#       operation on list does change the orginal list.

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

# some list object's methods
print("a1        => ", a1)
print("len       => ", len(a1))
print()
a1.append(10)                         # add 10 to the end of the list
print('a1.append(10)     => ', a1)
a1.clear()                            # clear all objects in the list
print('a1.clear()        => ', a1)
n7 = a1.count(7)                      # count all objects with value 7 in the list
print('a1.count(7)       => ', n7)
a1.extend(a3)                         # extend the list a1 with another list (an iterable)
print('a1.extend(a3)     => ', a1)
n40 = a1.index(40)                    # index of the first obejct with value 40
print('a1.index(40)      => ', n40)
a1.insert(-5,1)                       # insert object with value 1 at index -5
print('a1.insert(-5,1)   => ', a1)
o3 = a1.pop(3)                        # remove and return object at index 1 (default index is -1)
print('a1.pop(3)         => ', a1)
a1.remove(1e6)                        # remove object with value 1e6
print('a1.remove(1e6)    => ', a1)
a1.reverse()                          # reverse order of objects in the list
print('a1.reverse()      => ', a1)
a1.sort()                             # sort objects in the list (if sortable)
print('a1.sort()         => ', a1)
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of a4.index(1) ?
# Ans:

# Q2. What is the value of a4.index("1") ?
# Ans:

# Q3. What is the value of a4.count(1) ?
# Ans:

# Q4. What is the value of a4.count("1") ?
# Ans:

