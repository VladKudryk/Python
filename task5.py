day = 30

pos1 = day > 0
even1 = day % 2 == 0
res1 = pos1 and even1

print("День додатний:", pos1)
print("День парний:", even1)
print("Разом:", res1)

prod = 30 * 4

pos2 = prod > 0
even2 = prod % 2 == 0
res2 = pos2 and even2

print("Добуток додатний:", pos2)
print("Добуток парний:", even2)
print("Разом:", res2)