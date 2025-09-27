import csv
from re import match
import pandas
def addcontacts():
    f=open('contact_book_manager.csv','a')
    writer=csv.writer(f)
    writer.writerow(["Name","Phone_Number","email_address"])
    list=[]
    ans='y'
    while (ans=='y'):
        n=input("enetr yoour name \n")
        ph=input("enter your phone number \n")
        em=input("enter your enter your emal address \n")
        list.append([n,ph,em])
        ans=input("do you want to countinue(y/n)")
    writer.writerows(list)
    f.close()
def searchcontacts():
    r=pandas.read_csv("contact_book_manager.csv")
    searcher=int(input("enter by which you want search the contact \n 1.Nmae \n 2. phone number \n 3. email \n enetr number[1,2,3]"))
    match searcher :
        case 1:
            nsearch=input("enter the name")
            pqw=r[r['Name'] == nsearch]
            print(pqw)
        case 2:
            phsearch=input("enter the phone number")
            print(r[r['Phone_Number']==phsearch])
        case 3:
            emsearch=input("enter the email")
            print(r[r['email address']==emsearch])
def analysis():
    r=pandas.read_csv("contact_book_manager.csv")
    analyser=int(input("how do you want to analyse this file \n 1. details \n 2. describe \n 3. info "))
    match analyser :
        case 1:
            print(r.describe)
        case 2:
            print(r.describe())
        case 3:
            print(r.info)
ans ='y'
while ans=='y':
    menudriver=int(input("what do you want to with the contact manager \n 1. add files \n 2. search contacts \n 3. analyse \n enetr a number [1,2,3] \n"))
    match menudriver:
        case 1:
            addcontacts()
        case 2:
            searchcontacts()
        case 3:
            analysis()
    ans=input("do you want countinue (y/n)")
print("thank you ")
exit()
