l=[]
l1=[]
n=int(input("Enter a number: "))
for i in range(1,n+1):
    l.append(i)
print(l)
def double(x):

    for i in range(len(l)):
        l1.append(double(l[i]))
print(l1)
