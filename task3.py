name = "Vlad"
surname = "Kudryk"
group = "IT-32"

def get_initials(name: str, surname: str) -> str:
    """Повертає ініціали у форматі І.П."""
    return f"{name[0].upper()}.{surname[0].upper()}."

def count_letters(text: str, letter: str = "a") -> int:
    """Повертає кількість входжень літери у тексті."""
    count = 0
    for char in text.lower():
        if char == letter.lower():
            count += 1
    return count

def count_vowels(text: str) -> int:
    """Повертає кількість голосних літер у тексті."""
    vowels = "aeiouy"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count

def reverse_text(text: str) -> str:
    """Повертає текст у зворотному порядку."""
    res = ""
    for char in text:
        res = char + res
    return res

def main():
    print(f"{name} {surname}, {group}")
    print(f"Ініціали: {get_initials(name, surname)}")
    c = len(surname)
    print(f"Кількість літер у прізвищі: {c}")
    
    vowels = count_vowels(surname)
    print(f"Голсні: {vowels}, приголосні: {c - vowels}")
    
    for v in "aeiouy":
       print(f"{v}: {count_letters(surname, letter=v)}")
    
    print(f"Літера за замовчуванням 'a': {count_letters(surname)}")
    print(f"Зворотній текст: {reverse_text(surname)}")

    print(f"Docstring: {count_letters.__doc__}")
    print(f"Анотації: {count_letters.__annotations__}")

if __name__ == "__main__":
    main()
