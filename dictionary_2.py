#
# FILE: dictionary_3.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Dictionary methods**
#
# Methods are functions associated with objects/classes.

# Note: Since dictionary is "mutable",
#       operation on dictionary does change the orginal dictionary.

# Create an empty dictionary.
c0 = {}

# Create a dictionary with integers as keys, where keys can act as indices.
c1 = {0: 5, 1: 6, 2: 7, 3: 8, 4: 9}

# Create a dictionary with integers as keys.
c2 = {56: 24, 57: 25, 58: 30, 59: 35, 60: 24}

# Create a dictionary with strings as keys.
c3 = {
       "str": 15,
       "con": 12,
       "dex": 14,
       "int": 18,
       "wis": 18,
     }

# Create a dictionary with mixed objects (hashable) as keys
c4 = {
       "id": 6110611234,
       "name": "Ethan",
       101: True,
       102: True,
       103: False,
     }

# Create a dictionary with mixed objects (hashable) as values
c5 = {
      "type": "midterm",
      "subject": [101, 102, 103],   ## note: trailing comma is allowed
     }

# some dictionary object's methods
print("c1        => ", c1)
print("len       => ", len(c1))
print()
n1 = c1.get(1)                        # get value for key 1
print('c1.get(1)         => ', n1)
items = c1.items()                    # dictionary items: list of key-value pair tuple
print('c1.items()        => ', items)
keys = c1.keys()                      # dictionary keys: list of keys
print('c1.keys()         => ', keys)
values = c1.values()                  # dictionary values: list of values
print('c1.keys()         => ', values)
o3 = c1.pop(3)                        # remove the specified key and retured the corresponding value
print('c1.pop(3)         => ', c1)
o3 = c1.popitem()                     # remove some key-value pair and return as a 2-tuple
print('c1.popitem()      => ', c1)
c1.setdefault(3,0)                    # insert a key with specified default value (if key is not in the dictionary)
print('c1.setdefault(3)  => ', c1)
c1.clear()                            # clear all items in the dictionary c1
print('c1.clear()        => ', c1)
c1.update(c2)                         # update c1 with another dictionary c2
print('c1.update(c2)     => ', c1)
print()


# ===============================
# Answer the following questions.

# Q1. What is the value of c4.get(101) ?
# Ans:

# Q2. What is the value of c5.get("type") ?
# Ans:

# Q3. What is the value of c5.get("subject")[1] ?
# Ans:

