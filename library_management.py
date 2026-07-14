import mysql.connector as mycon
con=mycon.connect(host='localhost',user='root',passwd='sanidhy')
cur=con.cursor()
cur.execute("create database if not exists library")
cur.execute("use library")
cur.execute("create table if not exists library_management(Book_num int,BOOK_name varchar(75),Book_issuer varchar(75))")
con.commit()
ans='y'
while ans=='y':
    print("1.add record \n 2.search record \n 3.delete record \n 4.update record \n 5.exit")
    c=int(input("enetr a choice(numbber)"))
    if c==1:
        bnum=int(input("enter the book number"))
        bname=input("enter book name")
        bown=input("enter the issuer/owner of the book")
        cur.execute("insert into library_management values ({},{},{})").format(bnum,bname,bown)
    elif c==2:
        bnum=int(input("enter the book number to be searched"))
        cur.execute("select * from library_mannagement where book_num={}").format(bnum)
        result=cur.fetchall
        for r in result:
            print(r)
    elif c==3:
        bnum=int(input("enter the book number to be deleted"))
        cur.execute("delete from library_mannagement where book_num={}").format(bnum)
    elif c==4:
        bnum=int(input("enter the book number to be updated"))
        bnum_new=int(input("enter the new book number"))
        bname=input("enter new book name")
        bown=input("enter the new issuer/owner of the book")
        cur.execute("update library_management set({},{},{})").format(bnum_new,bname,bown)
    elif c==5:
        exit()
    ans=input("do you want to continue(y/n)")