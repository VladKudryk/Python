surname = "Kudryk"         
c = len(surname)
 
grades = [9, 8, 8, 6, 7, 7, 8, 9]  
 
print("Grades:", grades)

print("Count:", len(grades))
print("Sum:", sum(grades))
print("Best:", max(grades))
print("Worst:", min(grades))
print("Average: {:.2f}".format(sum(grades) / len(grades)))
 
sorted_desc = sorted(grades, reverse=True)
print("Sorted (best to worst):", sorted_desc)
print("Original grades:", grades)
 
print("Top 3:", sorted_desc[:3])
print("Bottom 3:", sorted_desc[-3:])
 
worst_index = grades.index(min(grades)) + 1
print("Worst grade position:", worst_index)
 
avg = sum(grades) / len(grades)
above_avg = [g for g in grades if g > avg]
print("Above average:", above_avg)
print("Count above average:", len(above_avg))
 
print("Has 12:", 12 in grades)
print("Has 1:", 1 in grades)
 
grades.append(c % 12 + 1)
print("After append:", grades)
 
grades.insert(0, 12)
print("After insert at start:", grades)
 
grades.remove(min(grades))
print("After removing worst:", grades)
 
removed = grades.pop()
print("Removed last element:", removed)
print("After pop:", grades)
 
print("Count of 12:", grades.count(12))
 
result = grades.sort()
print("Sorted grades:", grades)
print("sort() returned:", result)