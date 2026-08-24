print("Кудрик Влад ІТ-32")

a = float(input("Введіть перше число: "))
operation = input("Введіть операцію: ")
b = float(input("Введіть друге число: "))

if operation == "+":
    result = a + b
    print(f"{a} + {b} = {result:.4f}")

elif operation == "-":
    result = a - b
    print(f"{a} - {b} = {result:.4f}")

elif operation == "*":
    result = a * b
    print(f"{a} * {b} = {result:.4f}")

elif operation == "/":
    if b == 0:
        print("Неможливо ділити на нуль")
    else:
        result = a / b
        print(f"{a} / {b} = {result:.4f}")

elif operation == "//":
    if b == 0:
        print("Неможливо ділити на нуль")
    else:
        result = a // b
        print(f"{a} // {b} = {result:.4f}")

elif operation == "%":
    if b == 0:
        print("Неможливо ділити на нуль")
    else:
        result = a % b
        print(f"{a} % {b} = {result:.4f}")

elif operation == "**":
    result = a ** b
    print(f"{a} ** {b} = {result:.4f}")

else:
    print("Невідома операція")