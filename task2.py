name = "Vlad"
surname = "Kudryk"
group = "IT-32"

print(f"{name} {surname} {group}")

num = int(input("Введіть число: "))
temp = abs(num)

count = 0
sum_digits = 0
max_digit = 0
min_digit = 9
reverse_num = 0

if temp == 0:
    count = 1
    min_digit = 0
else:
    while temp > 0:
        digit = temp % 10
        count += 1
        sum_digits += digit
        
        if digit > max_digit:
            max_digit = digit
        if digit < min_digit:
            min_digit = digit
            
        reverse_num = reverse_num * 10 + digit
        temp = temp // 10

print(f"Кількість цифр: {count}")
print(f"Сума цифр: {sum_digits}")
print(f"Найбільша цифра: {max_digit}, Найменша цифра: {min_digit}")
print(f"Число у зворотному порядку: {reverse_num}")