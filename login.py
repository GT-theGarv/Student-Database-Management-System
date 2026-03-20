from tkinter import *
from tkinter import messagebox
from PIL import ImageTk

def login():
    if usernameentry.get()=="" or userpassentry.get()=="":
        messagebox.showerror("Error", "Please fill all the fields")
    elif usernameentry.get()=="admin" and userpassentry.get()=="1234":
        messagebox.showinfo("Success", "Login successful")
        window.destroy()
        import sms
        
    else:
        messagebox.showerror("Error", "Invalid username or password")

window=Tk()
window.geometry("1280x700+0+0")
window.resizable(False,False)
window.title("Student Management System")

Image=ImageTk.PhotoImage(file="login bg.jpg")
bglabel=Label(window,image=Image)
bglabel.place(x=0,y=0)

loginframe=Frame(window,bg="white")
loginframe.place(x=400,y=150)
logoimage=PhotoImage(file="logo.png")
logolabel=Label(loginframe,image=logoimage)
logolabel.grid(row=0,column=0,columnspan=2)

userlabel=Label(loginframe,text="Username",font=("times new roman",15,"bold"),bg="white")
userlabel.grid(row=1,column=0,sticky="w",padx=10)
usernameentry=Entry(loginframe,font=("times new roman",15),bd=5)
usernameentry.grid(row=1,column=1)

userpasslabel=Label(loginframe,text="Password",font=("times new roman",15,"bold"),bg="white")
userpasslabel.grid(row=2,column=0,sticky="w",padx=10)
userpassentry=Entry(loginframe,font=("times new roman",15),bd=5)
userpassentry.grid(row=2,column=1)

loginbutton=Button(loginframe,text="Login",font=("times new roman",15,"bold"),bg="white",command=login)
loginbutton.grid(row=3,column=0,columnspan=2,pady=10)

window.mainloop() 