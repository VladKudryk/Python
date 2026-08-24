print("Кудрик Влад ІТ-32")

ball = input("Введіть бал (ціле число): ")
missed = input("Введіть кількість пропущених занять: ")
 
if not ball:
    print("Бал не було введено.")
else:
    ball = float(ball)

    if ball != int(ball):
        print("Бал повинен бути цілим числом.")
    else:
        ball = int(ball)
        missed = int(missed)

        if ball < 0 or ball > 100:
            print("Бал повинен бути від 0 до 100.")
        else:
            if ball >= 90:
                grade = "A"
            elif ball >= 82:
                grade = "B"
            elif ball >= 74:
                grade = "C"
            elif ball >= 64:
                grade = "D"
            elif ball >= 60:
                grade = "E"
            else:
                grade = "F"

            if missed > 16 * 0.3:
                print("Кількість пропущених занять перевищує 30% від загальної кількості занять.")

            if ball >= 60 and missed <= 16 * 0.3:
                result = "Успішно"
            else:
                result = "Не успішно"

            print(f"Ball: {ball}, Grade: {grade}, Result: {result}")