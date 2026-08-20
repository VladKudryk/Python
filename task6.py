name = input("Ім'я: ")
age = int(input("Вік: "))

diap = 18 <= age <= 60
parni = age % 2 == 0
obidvi = diap and parni
hochabodna = diap or parni

do_60 = 60 - age

print("Вік від 18 до 60:", diap)
print("Вік парний:", parni)
print("Обидві умови (and):", obidvi)
print("Хоча б одна (or):", hochabodna)
print("Років до 60 залишилось:", do_60)