list=[]
for i in range(5):
    list.append(int(input(f'Write Number {i+1}:')))

nlist=[]
for i in list:
    if i%2==0:
        nlist.append(i)

print(nlist)        