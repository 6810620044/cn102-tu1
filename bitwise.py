#
# FILE: bitwise.py
# TASK: lab_06
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

#
# Test bitwise operators.
#

# initialize variables
a = 0x01
b = 0xff
c = 0xf0
i = 0

# "#" will put prefix 0x or 0X
print(f"a = {a:#04x}, b = {b:#04x}, c = {c:#04x}")
print()

"""
{   => start format identifier
0:  => first parameter
#   => use "0x" prefix
0   => pad with zeroes
4   => minimum field width, including leading "0x" from "#"
x   => displayed in hexadecimal number, using lowercase letters for a-f
}   => end format identifier
"""

# ~a (1's complement, i.e.  flip bits, 0 => 1, 1 => 0)
# Note: Python3 use inifinite numbers of leading 1's
#       when repesenting negative numbers using 2's complement
print(f"{i:2}: ~a")
print(f"{i:2}: ~{a:#04x} => {~a:#04x}")
i = i + 1

# a & b
print(f"{i:2}: a & b")
d = (a & b)
print(f"{i:2}: {a:#04x} & {b:#04x} => {d:#04x}")
i = i + 1

#
# Write similar "print" statements that corresponds
# to the following expressions.
#
# See examples in line 35-37 or line 40-43
#

# a | b





# b & c





# a ^ b





# ~b & c





# b & ~c






