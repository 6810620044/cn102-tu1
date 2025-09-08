#
# FILE: arithmetic_2.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

#
# Test arithmetic operators.
#

# initialise variables
a = 0.5
b = 1e1       # b = 1 x 10^1 = 10.0
c = 20E-2     # c = 20 x 10^-2 = 0.2
i = 0
print("a = {}, b = {}, c = {}".format(a, b, c))
print()

# print some results
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print()
print(f"{b} * {c} = {b * c}")
print(f"{b} / {c} = {b / c}")
print(f"{b} + {c} = {b + c}")
print(f"{b} - {c} = {b - c}")
print()

# multiplication, division
d = a * b * c
print(f"{i:2}: {a} * {b} * {c} = {d}")
i = i + 1

#
# Write assignment statements for "d" that corresponds
# to the following print statements. See example in line 33.
#

print(f"{i:2}: {a} / {b} / {c} = {d}")
i += 1

print(f"{i:2}: {a} * {b} / {c} = {d}")
i += 1

print(f"{i:2}: {a} / {b} * {c} = {d}")
i += 1

print()
# addition, subtraction

print(f"{i:2}: {a} + {b} + {c} = {d}")
i += 1

print(f"{i:2}: {a} + {b} - {c} = {d}")
i += 1

print(f"{i:2}: {a} - {b} + {c} = {d}")
i += 1

print(f"{i:2}: {a} - {b} - {c} = {d}")
i += 1

