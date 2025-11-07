#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()

import cgi
form=cgi.FieldStorage()

Bookid = form.getvalue("Bookid");
Bookname = form.getvalue("Bookname");
Author = form.getvalue("Author");
Total = form.getvalue("Total");


import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="users_data"
)

mycursor = mydb.cursor()

print(Bookid)
print(Bookname)

mycursor.execute("insert into books values(%s,%s,%s,%s)",(Bookid,Bookname,Author,Total))
mydb.commit()


print(mycursor.rowcount, "record inserted.")
print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/admin.html"></head><body></body></html>')


