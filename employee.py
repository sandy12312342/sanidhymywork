import mysql.connector as mycon
con=mycon.connect(host='localhost',user='root',passwd='sanidhy')
cur=con.cursor()
cur.execute("create database if not exists student_management")
cur.execute("use student_management")
cur.execute("create table if not exists student(PRN int,Name varchar(50),Year char(20),Branch varchar(9),Division_batch varchar(4));")
con.commit()
ans="y"
while (ans=="y"):
    print("1.add record \n 2. display record \n 3. update record \n 4. delete record \n 5. exit \n enter a choice(number)")
    c=int(input())
    if (c==1):
        print("enter PRN")
        p=int(input())
        print("enter name")
        n=input()
        print("enter year")
        y=int(input())
        print("enter branch")
        b=input()
        print("enter division and batch")
        db=input()
        cur.execute("insert into student values ({},{},{},{},{}").format(p,n,y,b,db)
        cur.commit()
    elif(c==2):
        cur.execute("select * from student")
        result=cur.fetchall()
        for row in result:
            print(row[0],row[1],row[2],row[3],row[4])
    elif c==3:
        print("enter PRN to be changed")
        p=int(input())
        print("enter new PRN")
        pn=int(input())
        print("enter name")
        n=input()
        print("enter year")
        y=int(input())
        print("enter branch")
        b=input()
        print("enter division and batch")
        db=input()
        cur.execute("select * from student where PRN is equal to {}").format(p)
        result=cur.fetchall()
        if cur.rowcount ==0:
            print("sudent not found")
        else:
            cur.execute("update student set PRN={},name={},year={},branch={},division_branch={} where empno = {};").format(pn,n,y,b,db,p)
    elif c==4:
        print("enter PRN to be deleted")
        p=int(input())
        cur.execute("delete from student where PRN= {};").format(p)
    elif c==5:
        print("thank you")
        exit()
