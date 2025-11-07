#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html")

print("Content-Type:text/html\r\n\r\n")
print()

import mysql.connector
import webbrowser

conn = mysql.connector.connect(user='root', password='',
                              host='localhost',database='users_data')

if conn:
    print ("Connected Successfully")
else:
    print ("Connection Not Established")

select_employee = """SELECT * FROM register1"""
cursor = conn.cursor()
cursor.execute(select_employee)
result = cursor.fetchall()

p = []

tbl = "<tr><th>first</th><th>last</th><th>Username</th><th>id</th><th>email</th><th>password</th></tr>"
p.append(tbl)

for row in result:

    a = "<tr><td>%s</td>"%row[0]
    p.append(a)
    b = "<td>%s</td>"%row[1]
    p.append(b)
    c = "<td>%s</td>"%row[2]
    p.append(c)
    d = " <td>%s</td>"%row[3]
    p.append(d)
    e = " <td>%s</td>"%row[4]
    p.append(e)
    f = " <td>%s</td>"%row[5]
    p.append(f)



contents = '''<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">
<html>
<head>
<link rel="stylesheet" type="text/css" href="style1.css">
<meta content="text/html; charset=ISO-8859-1"
http-equiv="content-type">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link rel="stylesheet" href="styleC.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">
<title>control panel</title>
<meta http-equiv="refresh" content="6; url=http://localhost/chanda/admin.html">

</head>
<body>
<div class="slider">
   <div class="title"><h1>Admin Panel</h1></div>
<div class="option">
 <ul>
     <li> <a href="adminadd.html"><span><i class="fa fa-book"></i></span> AddBook</a></li>
     <li> <a href="adminde.html"><span><i class="fa fa-trash-o"></i></span> DeleteBook</a></li>
     <li> <a href="adminstock.py"><span><i class="fa fa-book"></i></span>StockedBook</a> </li> 
     <li> <a href="issued.py"> <span><i class="fa fa-check"></i></span> IssuedBook</a></li>
     <li> <a href="#"> <span><i class="fa fa-registered"></i>  </span>Register</a></li>
     <li> <a href="index2.html"><span><i class="fa fa-sign-out"></i></span>Sign-out</a> </li>
 </ul>
</div>


</div>
<div class="header">
<h1>Library Management System</h1>

</div>
<div class="body">
    
<table>
%s
</table>
    

</div>

</body>
</html>
'''%(p)

filename = 'webbrowser2.html'

def main(contents, filename):
    output = open(filename,"w")
    output.write(contents)
    output.close()

main(contents, filename)    
webbrowser.open(filename)

if(conn.is_connected()):
    cursor.close()
    conn.close()