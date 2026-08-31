name = "Vlad"
surname = "Kudryk"
group = "IT-32"
d = 30
c = len(surname)

print(f"{name} {surname} {group}")

count = 0
sum_val = 0
prod_val = 1
even_count = 0
odd_count = 0

print(f"Числа від {d} до 31: ", end="")
for i in range(d, 32):
    print(i, end = " ")
    count += 1
    sum_val += i
    prod_val *= i
    if i % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print()
print(f"Кількість чисел: {count}")
print(f"Сума чисел: {sum_val}")
print(f"Добуток чисел: {prod_val}")
print(f"Середнє арифметичне чисел: {sum_val / count:.2f}")
print(f"Кількість парних чисел: {even_count},непарних чисел: {odd_count}")

w_count = 0
w_sum = 0
w_prod = 1
w_event = 0
w_odd = 0
curr = d

while curr <= 31:
    w_count += 1
    w_sum += curr
    w_prod *= curr
    if curr % 2 == 0:
        w_event += 1
    else:
        w_odd += 1
    curr += 1

print("Зворотний відлік:", end=" ")
for i in range(c, 0, -1):
    print(i, end=" ")
print()