# n=int(input('how many numbers are yoiu going to input: '))
l=[]
# for i in range(n):
#     # l.append(int(input(f'write Number {i+1}:')))
l.extend([1,2,3,45,67])
l.insert(0,0)
l.index(0)
print(sum(l))
print((sum(l))/5)