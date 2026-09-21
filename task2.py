grades_str = "95, 88, 100, 73, 81"
grades = [int(g) for g in grades_str.split(", ")]
 
average = sum(grades) / len(grades)
print(f"{average:.2f}")
print(max(grades))
print(min(grades))
 
print(" | ".join(str(g) for g in grades))
 
subjects_str = "Programming, Math, Physics, English, History"
subjects = subjects_str.split(", ")
 
for i, (subject, grade) in enumerate(zip(subjects, grades), start=1):
    print(f"{i:<3}{subject:<15}{grade:<5}")
 
longest_subject = max(subjects, key=len)
print(longest_subject)
print(len(longest_subject))