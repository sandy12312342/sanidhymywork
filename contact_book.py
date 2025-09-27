def addcontact():
    f=open("contact.txt",'a')
    ans='y'
    while ans=='y':
        n=input("enter your name ")
        p=input("enter your phone number ")
        e=input("enter your email ")
        f.write(n)
        f.write("\t")
        f.write(p)
        f.write("\t")
        f.write(e)
        f.write("\n")
        ans=input("do you want to countinue (y/n)")
def searchcontact():
    f=open("contact.txt","r")
    details=f.readlines()
    c=input("enetr the number to be searched")
    for r in details:
        if(c in r):
            print ("record found \n",r)
input("to add contacts type a \n to search contacts type s \n to print contacts type p ")

        
