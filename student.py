#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()

import cgi
form=cgi.FieldStorage()

first = form.getvalue("first");
last = form.getvalue("last");
username = form.getvalue("username");
id = form.getvalue("id");
email = form.getvalue("email");
password =form.getvalue("password");


import mysql.connector
con=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')

mycursor = con.cursor()

mycursor.execute("insert into register1 values(%s,%s,%s,%s,%s,%s)",(first,last,username,id,email,password))
con.commit()

print("You have successfully registered......")

print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/index2.html"></head><body></body></html>')

mycursor.close()
con.close()


