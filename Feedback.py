#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-type:text/html\r\n\r\n")
print('')

import cgi
form=cgi.FieldStorage()

name = form.getvalue("name");
email = form.getvalue("email");
number = form.getvalue("number");
comment = form.getvalue("comment");


import mysql.connector
con=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')
cur=con.cursor()

cur.execute("insert into Feedback values(%s,%s,%s,%s)",(name,email,number,comment))
con.commit()
if con.is_connected():
	print('Thank you for Feedback')

print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/Feedback(1).html"></head><body></body></html>')

cur.close()
con.close()