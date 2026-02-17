n=input("enetr a string ")
n=n.upper()
l1=list(n)
cnt=0
for i in range(0,len(l1)):
    if l1[i] in ['A','E','I','O','U']:
        cnt+=1
print(cnt)