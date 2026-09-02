name = "Vlad"
surname = "Kudryk"
group = "IT-32"

def read_grade(promt: str) -> int:
    """Зчитує оцінку від користувача."""
    while True:
        val = input(promt)
        if not val.isdigit():
            print(f"Помилка: введіть лише цифри.")
            continue
        num = int(val)
        if 0 <= num <= 100:
            return num
        else:
            print(f"Помилка: оцінка повинна бути від 0 до 100.")
        
def to_letter(grade:int) -> str:
    """Перетворює бали в букву без elif"""
    if grade >= 90: return "A"
    if grade >= 82: return "B"
    if grade >= 74: return "C"
    if grade >= 64: return "D"
    if grade >= 35: return "E"
    return "F"

def average(grades: list) -> float:
    """Обчислює середній бал"""
    return sum(grades) / len(grades)

def count_above(grades: list, limit: float) -> int:
    """Рахує кількість оцінок вищих за межу."""
    count = 0
    for g in grades:
        if g > limit:
            count += 1
    return count

def print_report(name: str, group: str, grades: list):
    """Виводить звіт про оцінки студента."""
    avg = average(grades)
    print("--- Звіт ---")
    print(f"Студент: {name}, група: {group}")
    print(f"Оцінки:", *grades)
    print(f"Середній бал {avg:.2f} -> {to_letter(avg)}")
    print(f"Найкращий: {max(grades)}, найгірший: {min(grades)}")
    print(f"Вище середнього: {count_above(grades, avg)}")
    
def main():
    print(f"{name} {surname}, {group}")
    
    n = max(3, len(name))
    grades = []
    
    for i in range(1, n + 1):
        grades.append(read_grade(f"Введіть оцінку {i}: "))
        
    print_report(f"{name} {surname}", group, grades)
    
if __name__ == "__main__":
    main()
    