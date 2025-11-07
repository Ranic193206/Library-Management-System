#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()
import cgi
form=cgi.FieldStorage()

Username = form.getvalue("Username");
Userid = form.getvalue("Userid");

import mysql.connector
con=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')

if con.is_connected():
            print(' ')


#print(Bookid)
#print(Authorname)
mycursor = con.cursor()
#query = """ SELECT * FROM 'register1' WHERE username = inputvalue' """

mycursor.execute("SELECT * FROM issued WHERE Userid ='%s'" % Userid)

myresult = mycursor.fetchone()
row_count = mycursor.rowcount
if row_count == 1:
    

     
    #print("issuebook")
    #print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/issue1.py"></head><body></body></html>')
    #cur=con.cursor()
    mycursor.execute("Delete from issued where Userid = '%s'" % Userid )
    con.commit()
    print("The book has been submitted successfully")
    print("<br>")

    print("\nDo you have another book to submit??")

    print("<a href='submitbook1.html'>YES</a>")
    print("<b>/</b>")
    print("<a href='home.html'>NO</a>")

    print("\n")

    mycursor.close()
    con.close()

else:
    print("This Book couldn't be Submitted!!")
    print("<br>")
    print("<a href='submitbook1.html'>Try Again</a>")
    print("<b>/</b>")
    print("<a href='home.html'>Return</a>")




