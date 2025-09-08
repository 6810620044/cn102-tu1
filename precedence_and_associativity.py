#
# FILE: precedence_and_associativity.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

#
# Test precedence and associativity rules.
#

# initialize variables
a = 10
b = 2
c = -5
i = 0
print(f"a = {a}, b = {b}, c = {c}")
print()

# a > b + c
print(f"{i:2}: a > b + c")
print(f"{i:2}: {a} > {b} + {c} => {a > b + c}")
i += 1

# a and b != c
print(f"{i:2}: a and b != c")
d = (a and b != c)
print(f"{i:2}: {a} and {b} != {c} => {d}")
i += 1

#
# Write similar print statements that corresponds
# to the following expression.
#
# See examples in line 21-23 or line 26-29.
#

# a * b + c





# a - b + 2





# a + b != c





# a < b or b + c





# not a and b or c





# not a or not b != c






