name = "Vlad"
surname = "Kudryk"

full_name = name + " " + surname
vowels = 0
consonants = 0

for char in full_name.lower():
    if char in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1

print(f"{full_name}")
print(f"Кількість голосних літер: {vowels}, Кількість приголосних літер: {consonants}")
print(f"Кількість літер у повному імені: {len(full_name)}")