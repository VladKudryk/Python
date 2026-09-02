name = "Vlad"
surname = "Kudryk"
group = "IT-32"
y = 2009

def print_age(year):
    print(f"Вік: {2026 - year}")
    
def get_age(year,current_year=2026):
    if year > current_year or year < 0:
        return -1
    return current_year - year
    print(f"після return")
    
def main():
    print(f"{name} {surname}, {group}")
    
    res = print_age(y)
    print(f"print_age повернула: {res}")
    
    age = get_age(y)
    print(f"Вік з get_age: {age}")
    print(f"Вік у місяцях: {age * 12}")
    print(f"Вік у тижнях: {age * 52}")
    
    print(f"Вік у 2030 році: {get_age(y, 2030)}")
    print(f"Некоректний рік 3000 повертає: {get_age(y, 3000)}")
    
if __name__ == "__main__":
    main()