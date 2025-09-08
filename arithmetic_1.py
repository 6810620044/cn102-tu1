#
# FILE: arithmetic_1.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

#
# Test arithmetic operators.
#

# initialize variables
a = 0xA  # hexadecimal (decimal 10)
b = 12   # decimal (decimal 12)
c = 0o5  # octal (decimal 5)
i = 0
print(f"a = {a}, b = {b}, c = {c}")
print()

# print some results
print(f"{a} ** {b} = {a ** b}")
print(f"{a} *  {b} = {a *  b}")
print(f"{a} /  {b} = {a /  b}")    # normal division
print(f"{a} // {b} = {a // b}")    # floor division
print(f"{a} %  {b} = {a %  b}")    # remainder (modulo)
print(f"{a} +  {b} = {a +  b}")
print(f"{a} -  {b} = {a -  b}")
print()
print(f"{b} ** {c} = {b ** c}")
print(f"{b} *  {c} = {b *  c}")
print(f"{b} /  {c} = {b /  c}")    # normal division
print(f"{b} // {c} = {b // c}")    # floor division
print(f"{b} %  {c} = {b %  c}")    # remainder (modulo)
print(f"{b} +  {c} = {b +  c}")
print(f"{b} -  {c} = {b -  c}")
print()

# multiplication, division, remainder (modulo)
d = a * b * c
print(f"{i:2}: {a} * {b} * {c} = {d}")
i = i + 1

#
# Write assignment statements for "d" that corresponds
# to the following print statements. See example on line 39.
#


print(f"{i:2}: {a} / {b} / {c} = {d}")   ## normal division
i = i + 1


print(f"{i:2}: {a} % {b} % {c} = {d}")
i = i + 1


print(f"{i:2}: {a} * {b} / {c} = {d}")
i = i + 1


print(f"{i:2}: {a} / {b} * {c} = {d}")
i = i + 1


print(f"{i:2}: {a} % {b} * {c} = {d}")
i = i + 1


print(f"{i:2}: {a} * {b} % {c} = {d}")
i = i + 1


print(f"{i:2}: {a} / {b} % {c} = {d}")
i = i + 1


print(f"{i:2}: {a} % {b} / {c} = {d}")
i = i + 1

print()
# addition, subtraction

print(f"{i:2}: {a} + {b} + {c} = {d}")
i = i + 1


print(f"{i:2}: {a} + {b} - {c} = {d}")
i = i + 1


print(f"{i:2}: {a} - {b} + {c} = {d}")
i = i + 1


print(f"{i:2}: {a} - {b} - {c} = {d}")
i = i + 1

