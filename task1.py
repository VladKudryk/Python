name = "Vlad"
surname = "Kudryk"
group = "IT-32"
y = 2009

def print_card():
    print(f"Ім'я: {name} {surname}")
    print(f"Група: {group}")
    print(f"Рік народження: {y}")

def print_card_args(name, surname, year, group=group):
    print(f"{name} {surname}, {group}, {year}")

def main():
    print("--- без параметрів, виклик 1 ---")
    print_card()
    print("--- без параметрів, виклик 2 ---")
    print_card()
    print("--- без параметрів, виклик 3 ---")
    print_card()

    print("--- позиційні аргументи ---")
    print_card_args(name, surname, y, group)

    print("--- іменовані аргументи ---")
    print_card_args(year=y, surname=surname, group=group, name=name)

    print("--- змішані аргументи ---")
    print_card_args(name, surname, group=group, year=y)

    print("--- аргументи за замовчуванням ---")
    print_card_args(name, surname, y)

if __name__ == "__main__":
    main()