# import everything from tkinter module
from tkinter import *
import tkinter as tk
from tkinter import messagebox

# create a tkinter window
root = Tk()


Canvas1=Canvas(root)
Canvas1.config(bg="RosyBrown")
Canvas1.pack(expand=True,fill=BOTH)

# Create a Button
#btn = Button(root, text = '	Welcome to our online library !', bd = '19',
						#command = root.destroy)
#btn.place(relx=0.28,rely=0.4,relwidth=0.45,relheight=0.1)
headingFrame1=Frame(root,bg="#FFBB00",bd=5)
headingFrame1.place(relx=0.2,rely=0.1,relwidth=0.6,relheight=0.15)

headingLabel=Label(headingFrame1,text="welcome to\nour online library",bg="black",fg='white',font=('Courier',15))
headingLabel.place(relx=0,rely=0,relwidth=1,relheight=1)


#label_frame = LabelFrame(root, text="Welcome to our online library")
#label_frame.pack(fill="both", expand="yes")


#Define the child frame and assign the text to be displayed in the child frame
#left1 = Label(label_frame, text="Select any option to continue")

#left1.pack()

  




btn1=Button(root,text="Add Book Details",bg='black',fg='white',command=root.destroy)
btn1.place(relx=0.28,rely=0.4,relwidth=0.45,relheight=0.1)

btn2=Button(root,text="Delete Book",bg='black',fg='white',command=root.destroy)
btn2.place(relx=0.28,rely=0.5,relwidth=0.45,relheight=0.1)

btn3=Button(root,text="View Book",bg='black',fg='white',command= root.destroy)
btn3.place(relx=0.28,rely=0.6,relwidth=0.45,relheight=0.1)

btn4=Button(root,text="Issue Book to Student",bg='black',fg='white',command=root.destroy)
btn4.place(relx=0.28,rely=0.7,relwidth=0.45,relheight=0.1)

btn5=Button(root,text="Return Book",bg='black',fg='white',command=root.destroy)
btn5.place(relx=0.28,rely=0.8,relwidth=0.45,relheight=0.1)

  
root.mainloop()
