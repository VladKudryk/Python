print("Кудрик Влад ІТ-32")

number = input("Введіть число(ціле): ")

if not number:
    print("Число не було введено.")
else:
    number = float(number)

    if number != int(number):
        print("Число повинно бути цілим числом.")
    else:
        number = int(number)

if number > 0:
    print("Це число додатнє")
elif number < 0:
    print("Це число від'ємне")
else:
    print("Це число нуль")

if number != 0:
    if number % 2 == 0:
        print("Це число парне")
    else:
        print("Це число непарне")