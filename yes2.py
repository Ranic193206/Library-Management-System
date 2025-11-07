#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()

from datetime import datetime, timedelta

import cgi
form=cgi.FieldStorage()



Bookname = form.getvalue("bookname");
Username = form.getvalue("username");
Userid = form.getvalue("userid");
DT= datetime.now()

Due_Time= datetime.now() + timedelta(days=7)







import mysql.connector
con=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')

mycursor = con.cursor()

mycursor.execute("insert into issued values(%s,%s,%s,%s,%s)",(Bookname,Username,Userid,DT,Due_Time))
con.commit()

print("The Book has been issued successfully")
print("<br>")
print("Want to search another book?")

print("<a href='issuebook.html'>YES</a>")
print("<b>/</b>")
print("<a href='home.html'>NO</a>")

print("\n")


mycursor.close()
con.close()

