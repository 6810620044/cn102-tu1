#
# FILE: dictionary_1.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

# **Dictionary**
#
# A dictionary is a collection of unodered key-value pair(s).
# A dictionary literal is enclosed by a pair of braces "{ }".
#
# Key and value are separated by a colon ":".
# There can be spaces on either side of the colon, e.g. " : ".
#
# Note: dictionary is "mutable", i.e. its key-value pairs can be changed.
#

# **Dictionary key**
#
# A dictionary's keys are almost arbitrary values.
# Each key must be hashable.
# This means that any mutatble object cannot be used as a dictionary's key.
#
# Although any hashable value can be used as a key,
# normal usage should use only integers and strings.

# **Dictionary value**
#
# A dictionary's values can be any object values.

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


print("c0      => ", c0)
print("len(c0) => ", len(c0))
print("c1      => ", c1)
print("len(c1) => ", len(c1))
print("c2      => ", c2)
print("len(c2) => ", len(c2))
print("c3      => ", c3)
print("len(c3) => ", len(c3))
print("c4      => ", c4)
print("len(c4) => ", len(c4))
print()

# Note: The following keys happen to be the same numbers that can be used as indices.
print("c1[0]   => ", c1[0])
print("c1[1]   => ", c1[1])
print("c1[2]   => ", c1[2])
print("c1[3]   => ", c1[3])
print("c1[4]   => ", c1[4])
#print("c1[5]   => ", c1[5])   ## KeyError
print()
print("c2[56]  => ", c2[56])
print("c2[57]  => ", c2[57])
print()
print("c3['str'] => ", c3['str'])
print("c3['con'] => ", c3['con'])
print()
print("c4['id']   => ", c4['id'])
print("c4['name'] => ", c4['name'])
print("c4[101]    => ", c4[101])


# ===============================
# Answer the following questions.

# Q1. What is the value of c5['type'] ?
# Ans:

# Q2. What is the value of c5['subject'][1] ?
# Ans:

# Q3. What is the value of c5['subject'][-1] ?
# Ans:

# Q4. What is the value of len(c5['type'][-10:]) ?
# Ans:

