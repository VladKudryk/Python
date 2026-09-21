about = "I am studying Python in college and like playing games."
 
words = about.split()
print(len(words))
print(max(words, key=len))
print(" ".join(words[::-1]))
 
a_count = about.lower().count("a")
print(a_count)
 
print(about.title())
print(about.replace(" ", "_"))
 
 
def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]
 
 
print(is_palindrome("Kudryk Vlad"))
print(is_palindrome("Never odd or even"))
 
day = 30
name = "Vlad"
 
 
def caesar_encrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result
 
 
def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)
 
 
encrypted = caesar_encrypt(name, day)
decrypted = caesar_decrypt(encrypted, day)
print(encrypted)
print(decrypted)