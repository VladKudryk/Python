name = "Vlad"
surname = "Kudryk"
group = "IT-32"

print(f"{name} {surname} {group}")

attempts = 0

while True:
    score = int(input("Введіть оцінку (0-100): ")) 
    attempts += 1
    
    if score < 0:
        print("Оцінка не може бути від'ємною.")
    elif score > 100:
        print("Оцінка не може бути більше 100.")
    else:
        print(f"Прийнято після {attempts} спроб.")
        break
    
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Оцінка: {grade}")