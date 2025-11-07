import tkinter
from tkinter import *
root = Tk()
root.geometry('100x100')

Canvas1=Canvas(root)
Canvas1.config(bg="DarkSalmon")
Canvas1.pack(expand=True,fill=BOTH)

btn = Button(root, text = 'Submit', bd = '8',
						command = root.destroy)

# Set the position of button on the top of window.
btn.pack(side = 'bottom')

lb1=Label(root,text="Book ID:",bg='black',fg='white')
lb1.place(relx=0.05,rely=0.2,relwidth=0.20,relheight=0.08)

bookInfo1 = Entry(root)
bookInfo1.place(relx=0.3,rely=0.2,relwidth=0.62,relheight=0.08)

        #title
lb2=Label(root,text="Title: ",bg='black',fg='white')
lb2.place(relx=0.05,rely=0.35,relwidth=0.20,relheight=0.08)

bookInfo2= Entry(root)
bookInfo2.place(relx=0.3,rely=0.35,relwidth=0.62,relheight=0.08)

        #author
lb3=Label(root,text="Author: ",bg='black',fg='white')
lb3.place(relx=0.05,rely=0.50,relwidth=0.20,relheight=0.08)

bookInfo3= Entry(root)
bookInfo3.place(relx=0.3,rely=0.50,relwidth=0.62,relheight=0.08)

        #bookstatus
lb4=Label(root,text="Status(Avail/issued) : ",bg='black',fg='white')
lb4.place(relx=0.05,rely=0.65,relwidth=0.20,relheight=0.08)

bookInfo4= Entry(root)
bookInfo4.place(relx=0.3,rely=0.65,relwidth=0.62,relheight=0.08)


 


#top = Tk()
#L1 = Label(root, text="BookId:")
#L1.pack( side = LEFT)
#E1 = Entry(root, bd =5)
#E1.pack(side = LEFT)


root.mainloop()


