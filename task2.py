def count_subjects(schedule):
    counts = {}
    for subjects in schedule.values():
        for s in subjects:
            counts[s] = counts.get(s, 0) + 1
    return counts
 
 
schedule = {
    "Mon": ["Programming", "Web_Design", "English"],
    "Tue": ["Databasess", "Programming"],
    "Wed": ["Web_Design", "English", "Databasess"],
    "Thu": ["Programming", "English"],
    "Fri": ["Databasess", "Web_Design"],
}
 
for day, subjects in schedule.items():
    print(day, len(subjects), ", ".join(subjects))
 
total = 0
for subjects in schedule.values():
    total += len(subjects)
print("Total:", total)
 
print(max(schedule, key=lambda d: len(schedule[d])))
 
all_subjects = set()
for subjects in schedule.values():
    all_subjects.update(subjects)
print(all_subjects, len(all_subjects))
 
print(set(schedule["Mon"]) & set(schedule["Wed"]))
print(set(schedule["Mon"]) - set(schedule["Wed"]))
 
counts = count_subjects(schedule)
print(counts)
 
rating = sorted(counts.items(), key=lambda item: item[1], reverse=True)
i = 1
for title, n in rating:
    print(i, title, n)
    i += 1