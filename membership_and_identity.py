#
# FILE: membership_and_identity.py
# TASK: lab_05
# LANG: PYTHON
# ID:   xxxxxxxxxx
#

#
# Test membership and identity operators.
#

# initialize variables
a = 50
b = 50.0
c = "50"
x = [50, "50"]
y = (50.0, "50")
z = {50, "50"}
p = a
q = b
r = c
s = x
t = y
u = z
i = 0
print(f"a = {a:<12} type: {type(a)}")
print(f"b = {b:<12} type: {type(b)}")
print(f"c = {c:<12} type: {type(c)}")
print(f"x = {str(x):<12} type: {type(x)}")
print(f"y = {str(y):<12} type: {type(y)}")
print(f"z = {str(z):<12} type: {type(z)}")
print()
print(f"p = {p:<12} type: {type(p)}")
print(f"q = {q:<12} type: {type(q)}")
print(f"r = {r:<12} type: {type(r)}")
print(f"s = {str(s):<12} type: {type(s)}")
print(f"t = {str(t):<12} type: {type(t)}")
print(f"u = {str(u):<12} type: {type(u)}")
print()

# a is c
print(f"{i:2}: a is b")
print(f"{i:2}: {a} is {c} => {a is c}")
i = i + 1

# a is p
d = a is p
print(f"{i:2}: a is p")
print(f"{i:2}: {a} is {p} => {d}")
i = i + 1

#
# Write similar "print" statements that corresponds
# to the following expressions.
#
# See examples in line 42-44 or line 47-50
#

# b is x





# c is not y





# p is not q





# r is c


print("a = {}, b = {}, c = {}".format(a, b, c))
print()

# (NOT a) AND (b > c)
print("{:2}: (not a) and (b > c)".format(i))
print("{:2}: (not {}) and ({} > {}) => {}".format(
    i, a, b, c, (not a) and (b > c)))
i = i + 1

# (a > b) OR (b < c)
print("{:2}: (a > b) or (b < c)".format(i))
d = ((a > b) or (b < c))
print("{:2}: ({} > {}) or ({} < {}) => {}".format(i, a, b, b, c, d))
i = i + 1

# a in x





# b not in z






