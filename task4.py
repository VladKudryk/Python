a = 30
b = 4
c = 6

t1 = a == 30
t2 = b<c
t3 = b < c < a

f1 = a<b
f2 = b >= c
f3 = a != 30

print(t1, type(t1))
print(t2, type(t2))
print(t3, type(t3))
print(f1, type(f1))
print(f2, type(f2))
print(f3, type(f3))