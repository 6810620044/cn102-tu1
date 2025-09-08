#
# FILE: arithmetic_3.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

#
# Test arithmetic operators.
#

# initialise variables
a = 1.0
b = 2e-1          # b = 2 x 10^-1 = 0.2
c = 0.001E2       # c = 0.001 x 10^2 = 0.1
i = 0

print(f"a = {a}, b = {b}, c = {c}")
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
i += 1

#
# Write assignment statements for "d" that corresponds
# to the following print statements. See example in line 34.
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

