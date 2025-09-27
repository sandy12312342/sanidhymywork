import mysql.connector as mycon
con=mycon.connect(host='localhost',user='root',passwd='sanidhy')
cur=con.cursor()
cur.execute("create database if not exists library")
