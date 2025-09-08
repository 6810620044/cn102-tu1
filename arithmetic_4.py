#
# FILE: arithmetic_4.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

#
# Test arithmetic operators (accuracy error in floating-point numbers).
#

# initialise varibles
a = 0.1
b = 1e-20
x = 0.100000000000000001
y = 1.00000000000000001e-20
i = 0

print(f"a = {a}")
print(f"b = {b}")
print(f"x = {x}")
print(f"y = {y}")
print()

# see same values of a, b, x, y but with 20 decimal places
print(f"a = {a:.20f}")
print(f"b = {b:.20f}")
print(f"x = {x:.20f}")
print(f"y = {y:.20f}")
print()

print(f"a = {a}, b = {b}, x = {x}, y = {y}")
d = a - x
print(f"{i:2}: {a} - {x} = {d}")
print(f"{i:2}: {a:.20f} - {x:.20f} = {d:.20f}")
i += 1

#
# Write assignment statements for d that corresponds
# to the following print statements. See example on line 33.
#

print(f"{i:2}: {a:.10f} - {x:.10f} = {d:.10f}")
i += 1


print(f"{i:2}: {b} - {y} = {d}")
i += 1


print(f"{i:2}: {b:.10f} - {y:.10f} = {d:.10f}")
i += 1

