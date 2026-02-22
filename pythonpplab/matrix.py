l1=[]
r=int(input("enetr a number of rows"))
c=int(input("enetr a number of columns"))

for i in range(0,r):
    l2=[]
    for j in range(0,c):
        n=int(input("enetr a number"))
        l2.append(n)
    l1.append(l2)
for i in range(0,r):
    for j in range(0,c):
        print(l1[i][j],end=" ")
    print()

print(l1)