#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()

print("hello")

import cgi
form=cgi.FieldStorage()

first = form.getvalue("first");
last = form.getvalue("last");
username = form.getvalue("username");
id = form.getvalue("id");
email = form.getvalue("email");
password =form.getvalue("password");

print(first)
print(last)


import mysql.connector
mydb=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')

if mydb.is_connected():
	print("connected")


mycursor = mydb.cursor()

sql = "INSERT INTO register (first, last, username, id, email, password) VALUES (%s, %s, %s, %s, %s)"
val = ("John", "Highway 21","oo","mm","hh")
mycursor.execute(sql, val)

mydb.commit()

print(mycursor.rowcount, "record inserted.")


print("record inserted.")





