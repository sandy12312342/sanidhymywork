import csv
from re import match
import pandas
def addcontacts():
    f=open('contact_book_manager.csv','a')
    writer=csv.writer(f)
    writer.writerow(["Name","Phone_Number","email address"])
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
    searcher=input("enter by which you want search the contact \n 1.Nmae \n 2. phone number \n 3. email \n enetr number[1,2,3]")
    match searcher :
        case 1:
            nsearch=input("enter the name")
            print(r[r[name==nsearch]])
        case 2:
            phsearch=input("enter the phone number")
            print(r[r[Phone_Number==phsearch]])
        case 3:
            emsearch=input("enter the email")
            print(r[r[email==emsearch]])
def analysis():
    r=pandas.read_csv("contact_book_manager.csv")
    analyser=input("how do you want to analyse this file \n 1. details \n 2. describe \n 3. info ")
    match analyser :
        case 1:
            print(r.describe)
        case 2:
            print(r.describe())
        case 3:
            print(r.info)
#main menu
while True:
    print("\n")
    print("Contaact book")
    print("1.to add a cotact")
    print("2.To search a contact")
    print("3.To analyse the program")
    ch=input("Enter the choice you want to display")
    if ch=="1":
        addcontacts()
    elif ch=="2":
        searchcontacts()
    elif ch=="3":
        analysis()
    else:
        break
