#!C:\Users\Chanda Rani Nath\AppData\Local\Programs\Python\Python39\python.exe
print("Content-Type:text/html")

print()

import mysql.connector
import webbrowser

conn = mysql.connector.connect(user='root', password='',
                              host='localhost',database='users_data')

select_employee = """SELECT * FROM books"""
cursor = conn.cursor()
cursor.execute(select_employee)
result = cursor.fetchall()

p = []

tbl = "<tr><th>Bookid</th><th>Bookname</th><th>Author</th><th>Total</th></tr>"
p.append(tbl)

for row in result:

    a = "<tr><td>%s</td>"%row[0]
    p.append(a)
    b = "<td>%s</td>"%row[1]
    p.append(b)
    c = "<td>%s</td>"%row[2]
    p.append(c)
    d = " <td>%s</td></tr>"%row[3]
    p.append(d)


contents = '''<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN">

<html>
<head>
    
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>control panel</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">
    <style type="text/css">
    @import url('https://fonts.googleapis.com/css2?family=Roboto+Slab&display=swap');
@import url('hb  ttps://fonts.googleapis.com/css2?family=Arvo&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Ubuntu:wght@300&display=swap');
*{
    margin:0;
    padding:0;
    box-sizing: border-box;
    font-family: sans-serif;
    list-style: none;
    text-decoration: none;
}

html {
    scroll-behavior: smooth;
  }

.slider{
   width:220px;
   min-height:100vh;
   background:rgb(27, 112, 128);
   position:fixed;
 }

.title{
    background:rgb(27, 112, 128);
    display:flex;
    align-items: center;
    height:40px;
    justify-content: center;
    border-bottom:2px solid white;

}

.slider h1{
    font-family: 'Ubuntu', sans-serif;    font-size:1.5rem;
    color:white;

}
.option{

    display: flex;
    justify-content: center;
    align-items: center;
    background:rgb(27, 112, 128);
   
}

.option ul li{
    padding:20px;
    font-size: 18px;
}

li a{
    color:white;
}

.header{
    background:rgb(7, 185, 240);lack;
    width:100%;
    height:40px;
    border-bottom:2px solid rgb(7, 185, 240);
    position:fixed;
    z-index:900;
    border-bottom:2px solid white;
} 

.header h1{
   color:white;
   margin-left:40%;
   transform-origin: center;
   border-bottom: 0px solid white;
}


.option ul li:hover{
  border-bottom:1.5px solid white;
    
}


.slider{
    border-right:2px solid rgb(255, 255, 255); ;
    z-index:999;
}

  input{
    
    width:400px;
    height:50px;
    font-size: 30px;


  }
  #sub{
    background: dodgerblue;
    color:white;
    margin-top: 10px;
  }
  form{
   
     width: 400px;
     margin-left:25%;
     margin-top:15%;
     animation:demo 1.5s ease;
      
  }

  @keyframes demo {
      from{margin-top:-40%;}
      to{margin-bottom:15%;}
      
  }

  form input{
      border-radius: 10px;
  }
p{
    font-size: 20px;
}

.body{
    width:100%;
    min-height:100vh;    
    background:rgb(187, 192, 194);
    position:relative;
    overflow:hidden;
   
   
}

.container{
    margin:-0;
    width:80%;
    min-height:100vh;
    display: flex;
    flex-direction: column;
    text-align: center;
    float:right;
    opacity:1;

  }
  body{
      width:100%;
      min-height: 100vh;
  }



.section2{
    margin-top: 200px;
    width:80%;
    min-height:100vh;
    background:black;
    color:white;
    
}
th{
    background: rosybrown;
    color: white;
    font-weight: bold;
    text-transform: uppercase;
   }

   table{
    margin: auto;
    height: 40vh;
    width: 40vw;
    border: 2px solid white;

   }

   td{
    background: orange;
    color: black;
    text-align: center;
   }
</style>

</head>
<body>
<div class="slider">
   <div class="title"><h1>Admin Panel</h1></div>
<div class="option">
 <ul>
     <li> <a href="#section1"><span><i class="fa fa-book"></i></span> AddBook</a></li>
     <li> <a href="#section2"><span><i class="fa fa-book"></i></span>StockedBook</a> </li> 
     <li> <a href=""> <span><i class="fa fa-check"></i></span> IssuedBook</a></li>
     <li> <a href=""> <span><i class="fa fa-registered"></i>  </span>Register</a></li>
     <li> <a href=""><span><i class="fa fa-sign-out"></i></span>Sign-out</a> </li>
 </ul>
</div>


</div>
<div class="header">
<h1>Library Management System</h1>
</div>
<div class="body">
    <div class="container" id="section1">
        <form action="addbook.py" method="post">
    
     <p>Book Id</p>  <input type="text" name="Bookid">
      <p>Book Name</p> <input type="text" name="Bookname">
      <p>Author Name</p>  <input type="text" name="Author">
      <p>Total</p><input type="text" name="Total">
    <br>
    
       <input id="sub" type="submit"value="INSERT-BOOK" name="submit">
      </form>
<div class="section2" id="section2">


    <table>
%s
</table>
        
    </div>
    

</div>
</body>
</html>

'''%(p)

filename = 'webbrowser.html'

def main(contents, filename):
    output = open(filename,"w")
    output.write(contents)
    output.close()

main(contents, filename)    
webbrowser.open(filename)

if(conn.is_connected()):
    cursor.close()
    conn.close()
    print("MySQL connection is closed.")    