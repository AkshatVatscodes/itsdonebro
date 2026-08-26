#Write a program to find the repeated (duplicate) elements in a given tuple.
t=(91,3,5,34,45,2,2,4,3,6,4,4)
d=[]

for i in t:
    l=t.count(i)
    if l>1 and i not in d:
        print(f' number {i} is in the tuple {l} times')
        d.append(i)
        


