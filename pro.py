#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html")
print("Content-Type:text/html\r\n\r\n")
print()

import mysql.connector

import cgi
form=cgi.FieldStorage()

Userid = form.getvalue("Userid");

Username =form.getvalue("Username");


mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="users_data"
)

#if mydb.is_connected():
	#print("successful")
#cur.execute("insert into register1 values(%s,%s,%s,%s,%s,%s)",(first,last,username,id,email,password))


#print(Userid)
#print(Username)


mycursor = mydb.cursor()
#query = """ SELECT * FROM 'register1' WHERE username = inputvalue' """

mycursor.execute("SELECT * FROM issued WHERE Userid ='%s'" % Userid)
myresult = mycursor.fetchone()
row_count = mycursor.rowcount
if row_count == 1:
    print("You have issued Book::")
    print("<br>")

    print(myresult)

    print('<html><head><meta http-equiv="refresh" content="5; url=http://localhost/chanda/profile.html"></head><body></body></html>')

else:
    print("You don't have any issued Book")
    print('<html><head><meta http-equiv="refresh" content="5; url=http://localhost/chanda/profile.html"></head><body></body></html>')


