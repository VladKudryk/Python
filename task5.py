name = "Vlad"
surname = "Kudryk"
group = "IT-32"
d = 30
c = len(surname)
n = d * c

print(f"{name} {surname} {group}")
print(f"n = {d} * {c} = {n}")

divisors_count = 0
divisors_sum = 0
print("Дільники:", end = " ")

for i in range(1, n + 1):
    if n % i == 0:
        print(i, end = " ")
        divisors_count += 1
        divisors_sum += i
print()

print(f"Кількість дільників: {divisors_count}, Сума дільників: {divisors_sum}")

for i in range(2, n):
    if n % i == 0:
        print(f"{n} це не просте число.")
        break
else:
    print(f"{n} це просте число.")
    
primes_count = 0
print(f"Прості числа до {n}:", end = " ")

for num in range(2, n + 1):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end = " ")
        primes_count += 1
print()

print(f"Кількість простих чисел: {primes_count}")