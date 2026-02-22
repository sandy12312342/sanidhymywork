import string
n=input("enetr a string ")
l1=list(n)
print(l1)
l2=l1
l2.reverse()
n1="".join(l2)
print(n1)
n1.strip()
if n1==n:
    print("it is palindrome")
else :
    print("it is not")