print("Кудрик Влад ІТ-32")

day = int(input("Введіть день: "))
month = int(input("Введіть місяць: "))
year = int(input("Введіть рік: "))

if year <= 0:
    print("Дата недійсна: рік повинен бути більшим за 0")
elif month < 1 or month > 12:
    print("Дата недійсна: місяць повинен бути від 1 до 12")
elif month == 2:
    if year % 400 == 0 or year % 4 == 0 and year % 100 != 0:
        days = 29
    else:
        days = 28

    if day < 1 or day > days:
        print(f"Дата недійсна: місяць 2 має лише {days} днів")
    else:
        print("Дата дійсна")
elif month == 4 or month == 6 or month == 9 or month == 11:
    if day < 1 or day > 30:
        print("Дата недійсна: цей місяць має лише 30 днів")
    else:
        print("Дата дійсна")
else:
    if day < 1 or day > 31:
        print("Дата недійсна: цей місяць має лише 31 день")
    else:
        print("Дата дійсна")