
def print_header(name, surname, group):
    print(f"{name} {surname}, {group}")
 
 
def print_table(subjects):
    print(f"{'#':<3}{'Subject':<15}{'Pairs':>6}{'Grade':>7}")
    for i, (title, pairs, grade) in enumerate(subjects, start=1):
        print(f"{i:<3}{title:<15}{pairs:>6}{grade:>7}")
 
 
def total_pairs(subjects):
    return sum(pairs for _, pairs, _ in subjects)
 
 
def most_pairs_subject(subjects):
    return max(subjects, key=lambda s: s[1])
 
 
def weakest_subject(subjects):
    return min(subjects, key=lambda s: s[2])
 
 
def titles_list(subjects):
    return [title for title, _, _ in subjects]
 
 
def grades_list(subjects):
    return [grade for _, _, grade in subjects]
 
 
def high_grade_titles(subjects, threshold=10):
    return [title for title, _, grade in subjects if grade >= threshold]
 
 
def print_histogram(subjects):
    for title, _, grade in subjects:
        print(f"{title}: {'#' * grade}")
 
 
def retake_weakest(subjects):
    title, pairs, grade = weakest_subject(subjects)
    new_grade = min(grade + 2, 12)
    updated = []
    for subj in subjects:
        if subj == (title, pairs, grade):
            updated.append((title, pairs, new_grade))
        else:
            updated.append(subj)
    print(f"Retake: {title} {grade} -> {new_grade}")
    return updated
 
 
def main():
    name = "Vlad"
    surname = "Kudryk"
    group = "IT-32"
 
    subjects = [
        ("Programming", 3, 11),
        ("Web_Design ", 2, 8),
        ("English    ", 2, 10),
        ("Data_basess", 1, 6),
    ]
 
    print_header(name, surname, group)
    print_table(subjects)
 
    print("Pairs per week:", total_pairs(subjects))
 
    mp_title, mp_pairs, _ = most_pairs_subject(subjects)
    print(f"Most pairs: {mp_title} ({mp_pairs})")
 
    w_title, _, w_grade = weakest_subject(subjects)
    print(f"Weakest subject: {w_title} ({w_grade})")
 
    print("Titles:", titles_list(subjects))
    grades = grades_list(subjects)
    print(f"Grades: {grades}, average: {sum(grades) / len(grades):.2f}")
 
    print("Grade 10+:", high_grade_titles(subjects))
 
    print_histogram(subjects)
 
    subjects = retake_weakest(subjects)
    print("Subjects:", subjects)
 
 
main()