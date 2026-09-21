me = {
    "name": "Vlad",
    "surname": "Kydryk",
    "group": "IT-32",
    "city": "Lutsk",
    "birth_year": 2009,
    "hobbies": ["chess", "running", "gym"],
}
 
for key, value in me.items():
    print(key, value)
 
print(list(me.keys()))
print(len(me))
 
print(me["group"])
print(me.get("email", "unknown"))

me["email"] = "vladc1124@gmail.com"
me["city"] = "Lutsk"
print(me.pop("birth_year"))
print(me)
 
print("phone" in me)