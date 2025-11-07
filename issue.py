#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()
import cgi
form=cgi.FieldStorage()

Studentname = form.getvalue("name");
Bookname = form.getvalue("bookname");

import mysql.connector

def get_laptop_detail(Bookname):
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='users_data',
                                             user='root',
                                             password='')

        cursor = connection.cursor()
        sql_select_query = """select * from books where Bookname = %s"""
        # set variable in query
        cursor.execute(sql_select_query, (Bookname,))
        # fetch result
        record = cursor.fetchall()

        for row in record:
            print("Bookid = ", row[0],"&nbsp;")
        
            print("   Bookname = ", row[1],"&nbsp;")
            print("   Author = ", row[2],"&nbsp;")
            print("   Total  = ", row[3],"&nbsp;")

    except mysql.connector.Error as error:
        print("Failed to get record from MySQL table: {}".format(error))

    finally:
        if connection.is_connected():
            
            #query = """ SELECT * FROM 'register1' WHERE username = inputvalue' """
            cursor.execute("SELECT * FROM books WHERE Bookname ='%s'" % Bookname)
            myresult = cursor.fetchone()
            row_count = cursor.rowcount
            if row_count == 1:
                #mycursor.execute("Delete from books where Bookid = '%s'" % Bookid)
                connection.commit()
                print("<br>")

                print("\nWant to issue this book??")

                print("<a href='yes.html'>YES</a>")
                print("<b>/</b>")
                print("<a href='home.html'>NO</a>")

                print("\n")

                
                cursor.close()
                connection.close()
            else:
             print("Sorry!!This Book is not in service")
             print('<html><head><meta http-equiv="refresh" content="2; url=http://localhost/chanda/issuebook.html"></head><body></body></html>')



        #cursor.close()
        #connection.close()
            #print("MySQL connection is closed")

get_laptop_detail(Bookname)



