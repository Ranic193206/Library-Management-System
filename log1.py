#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html")
print("Content-Type:text/html\r\n\r\n")
print()

import mysql.connector

import cgi
form=cgi.FieldStorage()

adminname = form.getvalue("adminname");

adminpass =form.getvalue("adminpass");

#print(adminpass)
#print(adminname)
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="users_data"
)

#if mydb.is_connected():
	#print("successful")
#cur.execute("insert into register1 values(%s,%s,%s,%s,%s,%s)",(first,last,username,id,email,password))




mycursor = mydb.cursor()
#query = """ SELECT * FROM 'register1' WHERE username = inputvalue' """

mycursor.execute("SELECT * FROM admin WHERE adminpass ='%s'" % adminpass)
myresult = mycursor.fetchone()
row_count = mycursor.rowcount
if row_count == 1:
    #print(password)
    print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/admin.html"></head><body></body></html>')

else:
    #print("Data Does Not Exist")
    print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/page.html"></head><body></body></html>')
