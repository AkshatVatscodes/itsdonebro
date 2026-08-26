n1=int(input('Write 1st Integer: '))
n2=int(input('Write 2st Integer: '))
d1=[]

for i in range(1,n1+1):
    if n1%i==0 and n2%i==0:
        d1.append(i)

hcf=max(d1)
print(f'hcf is {hcf}')        

lcm=(n1*n2)//hcf
print(f'lcm is {lcm}')       


