#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-type:text/html\r\n\r\n")
print('')



print("Thank You!!!")

import cgi
form=cgi.FieldStorage()

email= form.getvalue("email");
msg= form.getvalue("msg");


import mysql.connector
con=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')

if con.is_connected():
	print("")

mycursor = con.cursor()

#print(email)
#print(msg)

mycursor.execute("insert into com values(%s,%s)",(email,msg))
con.commit()
print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/index2.html"></head><body></body></html>')

mycursor.close()
con.close()

