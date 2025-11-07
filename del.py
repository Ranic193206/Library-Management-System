#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()
import cgi
form=cgi.FieldStorage()

Authorname = form.getvalue("Author");
Bookid = form.getvalue("Bookid");

import mysql.connector
con=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')

if con.is_connected():
            print('Connected to MySQL database')


#print(Bookid)
#print(Authorname)
mycursor = con.cursor()
#query = """ SELECT * FROM 'register1' WHERE username = inputvalue' """

mycursor.execute("SELECT * FROM books WHERE Bookid ='%s'" % Bookid)
myresult = mycursor.fetchone()
row_count = mycursor.rowcount
if row_count == 1:
    

     
    #print("issuebook")
    #print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/issue1.py"></head><body></body></html>')
    #cur=con.cursor()
    mycursor.execute("Delete from books where Bookid = '%s'" % Bookid)
    con.commit()
    print("deleted book successfully")
    print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/admin.html"></head><body></body></html>')


    mycursor.close()
    con.close()

else:
    #print("Data Does Not Exist")
    print("can't delete book")










