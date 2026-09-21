full_name = "Kudryk Vladyslav Olegovych"
 
clean_name = " ".join(full_name.split()).title()
print(clean_name)
print(len(clean_name))
 
surname, name, patronymic = clean_name.split()
 
print(surname[0])
print(surname[-1])
print(surname[::-1])
print(f"{surname} {name[0]}. {patronymic[0]}.")
print(surname[0] + name[0] + patronymic[0])
 
vowels = "aeiouAEIOU"
vowel_count = sum(1 for ch in clean_name if ch in vowels)
print(vowel_count)
 
group = "PZ-11"
dash_index = group.find("-")
before = group[:dash_index]
after = group[dash_index + 1:]
print(before)
print(after)
print(after.isdigit())
 
login = f"{name[0].lower()}.{surname.lower()}"
email = f"{login}@student.edu.ua"
print(login)
print(email)