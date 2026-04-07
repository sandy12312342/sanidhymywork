s1=input("enter a string")
s2=input("enter second string")
l1=list(s1)
l2=list(s2)
l3=[]
l4=[]
l5=[]
n=1
l12=[]
def substrings(l,s):
    global n
    print(l12)
    if n==1:
         for i in range(0,len(l)):
            for j in range(0,len(l)):
                l12.append(l[i]+l[j])
    else:
        for i in range(0,len(l)):
            for j in range(0,len(l)):
                l12.append(l12[i]+l[j])
    if n!=len(s):
        n+=1
        return substrings(l,s)
    else:
        return l12
l3=substrings(l1,s1)
n=1
l4=substrings(l2,s2)
print(l3)
print(l4)
    for i in range(0,len(l3)):
        for j in range(0,len(l4)):
            if len(l3[i])>len(l4[j]):
                for k in range(len(l4[j])):
                    if list(l3[i])[k]==list(l4[j])[k]:
                        l5.append(l4[j])
            elif len(l3[i])<len(l4[j]):
                for k in range(len(l3[i])):
                    if list(l3[i])[k]==list(l4[j])[k]:
                        l5.append(l3[i])
            else:
                for k in range(len(l3[i])):
                    if list(l3[i])[k]==list(l4[j])[k]:
                        l5.append(l3[i])
    print(l5)


