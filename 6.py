t=( ('ram', 1, 34), ('mohan', 2, 54), ('shyam', 3, 84), ('radhe', 4, 74), ('selmon', 5, 94),('hakla', 6, 24))
topper=t[0]
for student in t:
    if student[2]>topper[2]:
        topper=student

print(f' Top Student : {topper[0]}, Roll: {topper[1]}, Marks={topper[2]}')