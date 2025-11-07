#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html\r\n\r\n")
print()


import mysql.connector
con=mysql.connector.connect(user='root', password='',host='localhost',database='users_data')


if con.is_connected():
	            print('Connected to MySQL database')

