l=[]
for i in range(1,6):
    n=int(input("enetr a grade"))
    l.append(n)
sum=sum(l)
n=sum/5
print("average total marks are",sum)
print("average marks are",n)
print("grade is")
if n>90:
    print('A')
elif n>80 and n<90:
    print('B')
elif n>70 and n<80:
    print('C')
elif n>60 and n<70:
    print('D')
elif n>50 and n<60:
    print('E')