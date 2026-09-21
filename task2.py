surname = "Kudryk"
 
letters = list(surname.lower())
c = len(letters)
 
print("Letters:", letters)
print("Length:", c)
 
print("First:", letters[0])
print("Middle:", letters[c // 2])
print("Last (index):", letters[-1])
print("Last (len):", letters[len(letters) - 1])
 
print("First three:", letters[:3])
print("Without first three:", letters[3:])
print("Every second:", letters[::2])
print("Reversed:", letters[::-1])
print("Last two:", letters[-2:])
print("Slice of length 5 starting at position c:", letters[c:c + 5])
 
unique = []
for letter in letters:
    if letter not in unique:
        unique.append(letter)
print("Unique letters:", unique)
 
has_repeats = False
for letter in unique:
    count = letters.count(letter)
    if count > 1:
        has_repeats = True
        print(f"'{letter}' repeats {count} times")
if not has_repeats:
    print("No repeated letters")
 
print("Alphabetical order:", sorted(letters))
 