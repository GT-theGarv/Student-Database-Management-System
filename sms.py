from tkinter import *
from tkinter import ttk,messagebox
import mysql.connector as sql
import ttkthemes
import time
root=Tk()
root.geometry("1280x700+0+0")
root.resizable(False,False)
root.title("Student Management System")

def connect():
    def connectdb():
        global con,cur
        try:
            con=sql.connect(host=hostentry.get(),user=userentry.get(),password=passwordentry.get())
            cur=con.cursor()
            messagebox.showinfo("Success", "Connection successful")
        except sql.Error as e:
            messagebox.showerror("Error", "Error connecting to MySQL:")
        cur.execute("create database if not exists studentmanagementsystem")
        cur.execute("use studentmanagementsystem")
        cur.execute("create table if not exists studentdata(id int primary key auto_increment,name varchar(50),mobile varchar(20),email varchar(50),address varchar(100),gender char(1),dob varchar(20),date varchar(20),time varchar(20))")
        addstudent.config(state=NORMAL)
        searchstudent.config(state=NORMAL)
        deletestudent.config(state=NORMAL)
        updatestudent.config(state=NORMAL)
        showstudent.config(state=NORMAL)
    
    connectwindow=Toplevel()
    connectwindow.geometry("400x250+500+200")
    connectwindow.title("connect to database")
    connectwindow.resizable(False,False)
    hostlabel=Label(connectwindow,text="Host Name",font=("times new roman",15,"bold"))
    hostlabel.grid(row=0,column=0,padx=20)
    hostentry=Entry(connectwindow,font=("times new roman",15),bd=5)
    hostentry.grid(row=0,column=1,padx=10,pady=10)
    userlabel=Label(connectwindow,text="User Name",font=("times new roman",15,"bold"))
    userlabel.grid(row=1,column=0,padx=20,pady=10)
    userentry=Entry(connectwindow,font=("times new roman",15),bd=5)
    userentry.grid(row=1,column=1,padx=10,pady=10)
    passwordlabel=Label(connectwindow,text="Password",font=("times new roman",15,"bold"))
    passwordlabel.grid(row=2,column=0,padx=20,pady=10)
    passwordentry=Entry(connectwindow,font=("times new roman",15),bd=5,show="*")
    passwordentry.grid(row=2,column=1,padx=10,pady=10)
    connectbutton=Button(connectwindow,text="Connect",font=("times new roman",15,"bold"),bg="white",command=connectdb)
    connectbutton.grid(row=3,column=0,columnspan=2,pady=10)
    
def add():
    def adddata():
        if identry.get()=="" or nameentry.get()=="" or phoneentry.get()=="" or emailentry.get()=="" or addressentry.get()=="" or genderentry.get()=="" or dobentry.get()=="":
            messagebox.showerror("Error", "All fields are required")
        else:
            date=time.strftime("%d-%m-%Y")
            nowtime=time.strftime("%H:%M:%S")
            try:
                q="insert into studentdata(name,mobile,email,address,gender,dob,date,time) values(%s,%s,%s,%s,%s,%s,%s,%s)"
                cur.execute(q,(nameentry.get(),phoneentry.get(),emailentry.get(),addressentry.get(),genderentry.get(),dobentry.get(),date,nowtime))
                con.commit()
                cur.execute("select * from studentdata")
                data=cur.fetchall()
                for i in data:
                    studenttable.insert("",END,values=i)
            except:
                messagebox.showerror("Error", "Error inserting data into database")
                return

    addwindow=Toplevel()
    addwindow.grab_set()
    idlabel=Label(addwindow,text="ID",font=("times new roman",15,"bold"))
    idlabel.grid(row=0,column=0,padx=20,pady=10)
    identry=Entry(addwindow,font=("times new roman",15),bd=5,width=20)
    identry.grid(row=0,column=1,padx=10,pady=10)
    namelabel=Label(addwindow,text="Name",font=("times new roman",15,"bold"))
    namelabel.grid(row=1,column=0,padx=20,pady=10)
    nameentry=Entry(addwindow,font=("times new roman",15),bd=5,width=20)
    nameentry.grid(row=1,column=1,padx=10,pady=10)
    phonelabel=Label(addwindow,text="Phone",font=("times new roman",15,"bold"))
    phonelabel.grid(row=2,column=0,padx=20,pady=10)
    phoneentry=Entry(addwindow,font=("times new roman",15),bd=5,width=20)
    phoneentry.grid(row=2,column=1,padx=10,pady=10)
    emaillabel=Label(addwindow,text="Email",font=("times new roman",15,"bold"))
    emaillabel.grid(row=3,column=0,padx=20,pady=10)
    emailentry=Entry(addwindow,font=("times new roman",15),bd=5,width=20)
    emailentry.grid(row=3,column=1,padx=10,pady=10)
    addresslabel=Label(addwindow,text="Address",font=("times new roman",15,"bold"))
    addresslabel.grid(row=4,column=0,padx=20,pady=10)
    addressentry=Entry(addwindow,font=("times new roman",15),bd=5,width=20)
    addressentry.grid(row=4,column=1,padx=10,pady=10)
    genderlabel=Label(addwindow,text="Gender",font=("times new roman",15,"bold"))
    genderlabel.grid(row=5,column=0,padx=20,pady=10)
    genderentry=Entry(addwindow,font=("times new roman",15),bd=5,width=20)
    genderentry.grid(row=5,column=1,padx=10,pady=10)
    doblabel=Label(addwindow,text="Date of Birth",font=("times new roman",15,"bold"))
    doblabel.grid(row=6,column=0,padx=20,pady=10)
    dobentry=Entry(addwindow,font=("times new roman",15),bd=5,width=20)
    dobentry.grid(row=6,column=1,padx=10,pady=10)
    addstudentbutton=Button(addwindow,text="Add Student",font=("times new roman",15,"bold"),bg="white",command=adddata)
    addstudentbutton.grid(row=7,column=0,columnspan=2,pady=10)

def search():
    def searchdata():
        cur.execute("select * from studentdata where id=%s or name=%s or mobile=%s or email=%s or address=%s or gender=%s or dob=%s",(identry.get(),nameentry.get(),phoneentry.get(),emailentry.get(),addressentry.get(),genderentry.get(),dobentry.get()))
        data=cur.fetchall()
        studenttable.delete(*studenttable.get_children())
        for i in data:
            studenttable.insert("",END,values=i)
        
    searchwindow=Toplevel()
    searchwindow.grab_set()
    idlabel=Label(searchwindow,text="ID",font=("times new roman",15,"bold"))
    idlabel.grid(row=0,column=0,padx=20,pady=10)
    identry=Entry(searchwindow,font=("times new roman",15),bd=5,width=20)
    identry.grid(row=0,column=1,padx=10,pady=10)
    namelabel=Label(searchwindow,text="Name",font=("times new roman",15,"bold"))
    namelabel.grid(row=1,column=0,padx=20,pady=10)
    nameentry=Entry(searchwindow,font=("times new roman",15),bd=5,width=20)
    nameentry.grid(row=1,column=1,padx=10,pady=10)
    phonelabel=Label(searchwindow,text="Phone",font=("times new roman",15,"bold"))
    phonelabel.grid(row=2,column=0,padx=20,pady=10)
    phoneentry=Entry(searchwindow,font=("times new roman",15),bd=5,width=20)
    phoneentry.grid(row=2,column=1,padx=10,pady=10)
    emaillabel=Label(searchwindow,text="Email",font=("times new roman",15,"bold"))
    emaillabel.grid(row=3,column=0,padx=20,pady=10)
    emailentry=Entry(searchwindow,font=("times new roman",15),bd=5,width=20)
    emailentry.grid(row=3,column=1,padx=10,pady=10)
    addresslabel=Label(searchwindow,text="Address",font=("times new roman",15,"bold"))
    addresslabel.grid(row=4,column=0,padx=20,pady=10)
    addressentry=Entry(searchwindow,font=("times new roman",15),bd=5,width=20)
    addressentry.grid(row=4,column=1,padx=10,pady=10)
    genderlabel=Label(searchwindow,text="Gender",font=("times new roman",15,"bold"))
    genderlabel.grid(row=5,column=0,padx=20,pady=10)
    genderentry=Entry(searchwindow,font=("times new roman",15),bd=5,width=20)
    genderentry.grid(row=5,column=1,padx=10,pady=10)
    doblabel=Label(searchwindow,text="Date of Birth",font=("times new roman",15,"bold"))
    doblabel.grid(row=6,column=0,padx=20,pady=10)
    dobentry=Entry(searchwindow,font=("times new roman",15),bd=5,width=20)
    dobentry.grid(row=6,column=1,padx=10,pady=10)
    searchstudentbutton=Button(searchwindow,text="Search Student",font=("times new roman",15,"bold"),bg="white",command=searchdata)
    searchstudentbutton.grid(row=7,column=0,columnspan=2,pady=10)

def show():
    cur.execute("select * from studentdata")
    data=cur.fetchall()
    studenttable.delete(*studenttable.get_children())
    for i in data:
        studenttable.insert("",END,values=i)

def delete():
    indexing=studenttable.focus()
    print(indexing)
    content=studenttable.item(indexing)
    contentid=content["values"][0]
    cur.execute("delete from studentdata where id=%s",(contentid,))
    con.commit()
    messagebox.showinfo("Success", "Record deleted successfully")
    cur.execute("select * from studentdata")
    studenttable.delete(*studenttable.get_children())
    for i in cur.fetchall():
        studenttable.insert("",END,values=i)

def update():
    def updatedata():
        date=time.strftime("%d-%m-%Y")
        nowtime=time.strftime("%H:%M:%S")
        cur.execute("update studentdata set name=%s,mobile=%s,email=%s,address=%s,gender=%s,dob=%s,date=%s,time=%s where id=%s",(nameentry.get(),phoneentry.get(),emailentry.get(),addressentry.get(),genderentry.get(),dobentry.get(),date,nowtime,content["values"][0]))
        con.commit()
        messagebox.showinfo("Success", "Record updated successfully")
        updatewindow.destroy()
        show()
    updatewindow=Toplevel()
    updatewindow.grab_set()
    namelabel=Label(updatewindow,text="Name",font=("times new roman",15,"bold"))
    namelabel.grid(row=1,column=0,padx=20,pady=10)
    nameentry=Entry(updatewindow,font=("times new roman",15),bd=5,width=20)
    nameentry.grid(row=1,column=1,padx=10,pady=10)
    phonelabel=Label(updatewindow,text="Phone",font=("times new roman",15,"bold"))
    phonelabel.grid(row=2,column=0,padx=20,pady=10)
    phoneentry=Entry(updatewindow,font=("times new roman",15),bd=5,width=20)
    phoneentry.grid(row=2,column=1,padx=10,pady=10)
    emaillabel=Label(updatewindow,text="Email",font=("times new roman",15,"bold"))
    emaillabel.grid(row=3,column=0,padx=20,pady=10)
    emailentry=Entry(updatewindow,font=("times new roman",15),bd=5,width=20)
    emailentry.grid(row=3,column=1,padx=10,pady=10)
    addresslabel=Label(updatewindow,text="Address",font=("times new roman",15,"bold"))
    addresslabel.grid(row=4,column=0,padx=20,pady=10)
    addressentry=Entry(updatewindow,font=("times new roman",15),bd=5,width=20)
    addressentry.grid(row=4,column=1,padx=10,pady=10)
    genderlabel=Label(updatewindow,text="Gender",font=("times new roman",15,"bold"))
    genderlabel.grid(row=5,column=0,padx=20,pady=10)
    genderentry=Entry(updatewindow,font=("times new roman",15),bd=5,width=20)
    genderentry.grid(row=5,column=1,padx=10,pady=10)
    doblabel=Label(updatewindow,text="Date of Birth",font=("times new roman",15,"bold"))
    doblabel.grid(row=6,column=0,padx=20,pady=10)
    dobentry=Entry(updatewindow,font=("times new roman",15),bd=5,width=20)
    dobentry.grid(row=6,column=1,padx=10,pady=10)
    updatestudentbutton=Button(updatewindow,text="Update Student",font=("times new roman",15,"bold"),bg="white",command=updatedata)
    updatestudentbutton.grid(row=7,column=0,columnspan=2,pady=10)
    indexing=studenttable.focus()
    content=studenttable.item(indexing)
    nameentry.insert(0,content["values"][1])
    phoneentry.insert(0,content["values"][2])
    emailentry.insert(0,content["values"][3])
    addressentry.insert(0,content["values"][4])
    genderentry.insert(0,content["values"][5])
    dobentry.insert(0,content["values"][6])

def exit():
    res=messagebox.askyesno("Exit", "Do you want to exit?")
    if res:
        root.destroy()
    else:
        pass
def clock():
    date=time.strftime("%d-%m-%Y")
    current_time=time.strftime("%H:%M:%S")
    date_label.config(text=" Date: " + date  )
    clock_label.config(text=" Time: " + current_time)
    clock_label.after(1000,clock)
clock_label=Label(root,font=("times new roman",20,"bold"),bg="white")
clock_label.place(x=5,y=40)
date_label=Label(root,font=("times new roman",20,"bold"),bg="white")
date_label.place(x=5,y=5)
clock()

newlabel=Label(root,text="Student Management System",font=("arial",20,"italic bold"),bg="white")
newlabel.place(x=400,y=10)

connectbutton=Button(root,text="Connect Database",font=("times new roman",15,"bold"),bg="white",command=connect)
connectbutton.place(x=1100,y=10)

leftframe=Frame(root,bd=4,relief=RIDGE,bg="white")
leftframe.place(x=0,y=80,width=400,height=620)

addstudent=Button(leftframe,text="Add Student",font=("times new roman",15,"bold"),bg="white",command=add)
addstudent.grid(row=1,column=0,padx=125,pady=20)

searchstudent=Button(leftframe,text="Search Student",font=("times new roman",15,"bold"),bg="white",command=search)
searchstudent.grid(row=2,column=0,padx=125,pady=20)

deletestudent=Button(leftframe,text="Delete Student",font=("times new roman",15,"bold"),bg="white",command=delete)
deletestudent.grid(row=3,column=0,padx=125,pady=20)

updatestudent=Button(leftframe,text="Update Student",font=("times new roman",15,"bold"),bg="white",command=update)
updatestudent.grid(row=4,column=0,padx=125,pady=20)

showstudent=Button(leftframe,text="Show Students",font=("times new roman",15,"bold"),bg="white",command=show)
showstudent.grid(row=5,column=0,padx=125,pady=20)


exit=Button(leftframe,text="Exit",font=("times new roman",15,"bold"),bg="white",command=exit)
exit.grid(row=7,column=0,padx=125,pady=20)

rightframe=Frame(root,bd=4,relief=RIDGE,bg="white")
rightframe.place(x=350,y=80,width=900,height=620)
scrollbarx=ttk.Scrollbar(rightframe,orient=HORIZONTAL)
scrollbary=ttk.Scrollbar(rightframe,orient=VERTICAL)
studenttable=ttk.Treeview(rightframe,columns=("id","name","mobile","email","address","Gender","D.O.B.","Added date","Added time"),show="headings",\
                          xscrollcommand=scrollbarx.set,yscrollcommand=scrollbary.set)
scrollbarx.config(command=studenttable.xview)
scrollbary.config(command=studenttable.yview)
scrollbarx.pack(side=BOTTOM,fill=X)
scrollbary.pack(side=RIGHT,fill=Y)
studenttable.heading("id",text="ID")
studenttable.heading("name",text="Name")
studenttable.heading("mobile",text="Mobile")
studenttable.heading("email",text="Email")
studenttable.heading("address",text="Address")
studenttable.heading("Gender",text="Gender")
studenttable.heading("D.O.B.",text="Date of Birth")
studenttable.heading("Added date",text="Added Date")
studenttable.heading("Added time",text="Added Time")
studenttable.pack(fill=BOTH,expand=1)
root.mainloop()