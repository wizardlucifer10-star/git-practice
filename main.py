from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk 
from datetime import datetime
import  sqlite3
from tkinter import filedialog 
from tkinter import messagebox

conection = sqlite3.connect("student.db")
cursor = conection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
id integer primary key AUTOINCREMENT ,
Name TEXT NOT NULL,
AGE INTEGER ,
ADDRESS TEXT NOT NULL ,
CONTACT INTEGER NOT NULL,
Level Text not null)
""")

conection.commit()
#The Parent 
root = Tk()
root.state("zoomed")
root.title("School-Management-System")

img = Image.open("icon1.png")
img = ImageTk.PhotoImage(img)
root.iconphoto(False, img)

#Right mother Frame
right_frame = Frame(root,height = 900,width = 1000)
right_frame.pack(side = RIGHT)

#Title
head = Label(root,text = "School Management System",font = ('Lucida Handwriting',25))
head.place(x = 500,y = 10)
head.pack_propagate(False)

#line 
line = Label (right_frame,bg="black",)
line.place(y = 62, width = 1000,height = 1)

line1 = Label (right_frame,bg="black",)
line1.place(y = 630, width = 1000,height = 1)

height = Label (right_frame,bg="black",)
height.place(x = 10, height = 1000,width= 1)

height1 = Label (right_frame,bg="black",)
height1.place(x = 990, height = 1000,width= 1)


studentstotal = cursor.execute("""SELECT COUNT(id) FROM student """)
rows = cursor.fetchone()[0]

total_student = Label(right_frame,relief="ridge",
    bd=3,text = f"Total Students :  {rows}",width = 25,height = 5,bg = 'black',fg='white',font = ('italic',10))
total_student.place(x = 100,y = 80)

total_Teacher = Label(
    right_frame,
    text = "Total Teachers : ",
    width = 25,
    height = 5,
    bg = 'black'
    ,fg='white',
    font = ('italic',10),
    relief="ridge",
    bd=3
    )
total_Teacher.place(x = 400,y = 80)

now = datetime.now()
date = Label(
    right_frame,
    text = f"Date :  {now.date()}",
    bg = 'black'
    ,fg='white',
    relief="ridge",
    bd=3
    )
date.place(x = 705,y = 80,width = 200, height = 90,)

searcht = Label(right_frame,text = "Search : ",font = ("italic",20,"bold italic"))
searcht.place(x = 80,y = 190)
searchE =Entry(right_frame,)
searchE.place(x = 200,y = 200,height = 20,width = 200)
def searh():
    admin = searchE.get()
    if not admin :
        messagebox.showinfo("Title","Please Enter Name")
        return

    cursor.execute("""
        SELECT * FROM student
        WHERE id LIKE ?
    """, (f"{admin}",))

    row = cursor.fetchone()

    if row is None:
        messagebox.showerror("Not Found", "Student not found")
        return

    searchl = Toplevel(root)
    searchl.title("Search")
    searchl.geometry("400x400")
    searchl.resizable(False, False)

    firstline = Label(searchl, bg="black")
    firstline.place(y=10, height=1, width=400)

    secondline = Label(searchl, bg="black")
    secondline.place(x=10, height=400, width=2)

    thirdline = Label(searchl, bg="black")
    thirdline.place(y=370, width=400, height=2)

    fourthline = Label(searchl, bg="black")
    fourthline.place(x=390, height=400, width=2)

    details = Label(
        searchl,
        text="Student Details",
        font=("italic", 15, "bold italic")
    )
    details.place(y=340, x=130)

    namel = Label(
        searchl,
        text=f"Name : {row[1]}",
        font=("italic", 15, "bold italic")
    )
    namel.place(y=30, x=30)

    fifthline = Label(searchl, bg="black")
    fifthline.place(y=60, width=400, height=2)

    Age = Label(
        searchl,
        text=f"Age : {row[2]}",
        font=("italic", 15, "bold italic")
    )
    Age.place(y=80, x=30)

    sixthline = Label(searchl, bg="black")
    sixthline.place(y=110, width=400, height=2)

    Address = Label(
        searchl,
        text=f"Address : {row[3]}",
        font=("italic", 15, "bold italic")
    )
    Address.place(y=120, x=30)

    seventhline = Label(searchl, bg="black")
    seventhline.place(y=150, width=400, height=2)

    Contact = Label(
        searchl,
        text=f"Contact No : {row[4]}",
        font=("italic", 15, "bold italic")
    )
    Contact.place(y=160, x=30)

    eighthline = Label(searchl, bg="black")
    eighthline.place(y=190, width=400, height=2)

    Level = Label(
        searchl,
        text=f"Level : {row[5]}",
        font=("italic", 15, "bold italic")
    )
    Level.place(y=210, x=30)

    ninthline = Label(searchl, bg="black")
    ninthline.place(y=240, width=400, height=2)

    IDd = Label(
        searchl,
        text=f"ID : {row[0]}",
        font=("italic", 15, "bold italic")
    )
    IDd.place(y=260, x=30)

    tenthline = Label(searchl, bg="black")
    tenthline.place(y=300, width=400, height=2)

searchb = Button(right_frame,text = "Search",command = searh)
searchb.place(x = 410,y = 200,height = 20,width = 50)

line2 = Label (right_frame,bg="black",)
line2.place(y = 250,x = 10, width = 980,height = 1,)



# lineH = Label (right_frame,bg="black",)
# lineH.place(y = 330,x = 10, width = 980,height = 1,)

add_student = Label(right_frame,text = 'Add Student',font = ('italic',))
add_student.place(y = 300,x = 490)

name = Label(right_frame,text = "Name : ",font = ('italic',15,'bold italic'))
name.place(y = 350,x =40 )
namee = Entry(right_frame,font = ('italic',15,'bold italic'))
namee.place(y = 350,x =120 )

age = Label(right_frame,text = "Age : ",font = ('italic',15,'bold italic'))
age.place(y = 350,x =360 )
agee = Entry(right_frame,font = ('italic',15,'bold italic'))
agee.place(y = 350,x =430,width = 80 )

Level = Label(right_frame,text = "Level : ",font = ('italic',15,'bold italic'))
Level.place(y = 350,x =550 )
Levelc = ttk.Combobox(right_frame,font = ('italic',15,'bold italic'),state = "readonly")
Levelc.place(y = 350,x =660,width = 150)
Levelc['values'] = ("11",'12','BCA','BBS','BIT','CSIT','BBA')
Levelc.current(2)

address = Label(right_frame,text = 'Address :',font = ('italic',15,'bold italic'))
address.place(y = 400,x = 40)
addressE = Entry (right_frame,font = ('italic',15,'bold italic'))
addressE.place (y = 400, x = 140)

Contact = Label(right_frame,text = 'Contact :',font = ('italic',15,'bold italic'))
Contact.place(y = 400,x = 400)
ContactE = Entry (right_frame,font = ('italic',15,'bold italic'))
ContactE.place (y = 400, x = 500)

def addphoto():
    path = filedialog.askopenfilename()
    messagebox.showinfo("Pass","Not possible")


add_documents = Label (right_frame,text = "Add documents : ",font = ('italic',15,'bold italic'))
add_documents.place(y = 500,x = 40 )

def save():
    Name = namee.get().strip()
    Age = agee.get().strip()
    contact = ContactE.get().strip()
    address =addressE.get().strip()
    Level = Levelc.get().strip()
    if not Name or not Age or not contact or not address or not Level :
        img = Image.open("icon1.png")
        img = ImageTk.PhotoImage(img)
        root.iconphoto(False, img)
        messagebox.showwarning("Warn","Please fill up all data")
        return

    cursor.execute("""
INSERT INTO student(Name, AGE, ADDRESS, CONTACT, Level)
VALUES (?, ?, ?, ?, ?)
""", (Name, Age, address, contact, Level))

    conection.commit()
    messagebox.showinfo(f"Title",f"Student {Name} added to database Successfully ")
    
save = Button(right_frame,text = "Save",bg = 'green',fg = 'white',command = save)
save.place(y = 570,x = 850,height = 40,width = 100)
def display():
    new_window = Toplevel(root)
    new_window.geometry("500x300")
    new_window.title("Student Records")

    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()

    canvas = Canvas(new_window)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)

    scrollbar = Scrollbar(
        new_window,
        orient="vertical",
        command=canvas.yview
    )
    scrollbar.pack(side=RIGHT, fill="y")

    canvas.configure(yscrollcommand=scrollbar.set)

    # Frame inside Canvas
    frame = Frame(canvas)

    canvas.create_window(
        (0, 0),
        window=frame,
        anchor="nw"
    )

    # Put data inside the Frame
    for row in rows:
        label = Label(
            frame,
            text=f"{row[0]} {row[1]} {row[2]} {row[3]} ",
            font=("Arial", 15)
        )
        label.pack(pady=10)

    # Update scroll region
    frame.update_idletasks()
    canvas.configure(
        scrollregion=canvas.bbox("all")
    )

click_me = Button(right_frame,text = 'Click Me',font = ('italic',15,'bold italic'),command = addphoto)
click_me.place(y = 500,x =210 ,height = 26  )

#Left mother Frame 
left_frame = Frame(root,height = 900,width = 300,bg="#365e9e")
left_frame.pack(side=LEFT)
left_frame.pack_propagate(False)

#logo of left frame 
img = Image.open("icon1.png")
img = img.resize((200,200))
photo = ImageTk.PhotoImage(img)
logo = Label(left_frame, image=photo, bg="#365e9e")
logo.image = photo
logo.place(x=35,)

   #---Home
home = Button(left_frame,text="🏫 Home", font=("Segoe UI", 15, "bold"),cursor="hand2",relief="raised",command = display)
home.place(y=200,x = 15,width = 250,height = 60)
home.pack_propagate(False)
studentwin = None
framep = None
def students():
    global studentwin

    if studentwin is not None and studentwin.winfo_exists():
        studentwin.lift()
        return

    studentwin = Toplevel(root)
    studentwin.geometry("900x900")
    studentwin.state("zoomed")
    studentwin.configure(bg="#546175")

    img = Image.open("icon1.png")
    img = ImageTk.PhotoImage(img)
    studentwin.iconphoto(False, img)

    framem = Frame(studentwin, bg="#3e5f94")
    framem.place(x=300, y=10, height=600, width=600)

    framep = None

    def updates():
        nonlocal framep

        if framep is not None and framep.winfo_exists():
            framep.destroy()

        framep = Frame(framem, bg="#3e5f94")
        framep.pack(fill="both", expand=True, padx=5, pady=5)

        title = Label(framep, bg="#3e5f94", text="Update Student", font=("italic", 15, "bold italic"))
        title.place(x=190, y=10)

        name_label = Label(framep, bg="#3e5f94", text="Name : ", font=("italic", 15, "bold italic"))
        name_label.place(x=20, y=40)

        nameE = Entry(framep, font=("italic", 15, "bold italic"))
        nameE.place(x=100, y=38)

        results_frame = Frame(framep, bg="white")
        results_frame.place(x=20, y=100, width=550, height=470)

        canvas = Canvas(results_frame, bg="white")
        canvas.pack(side="left", fill="both", expand=True)

        scrollbar = Scrollbar(results_frame, orient="vertical", command=canvas.yview)
        scrollbar.pack(side="right", fill="y")

        canvas.configure(yscrollcommand=scrollbar.set)

        scroll_frame = Frame(canvas, bg="lightgray")
        canvas_window = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")

        def update_scroll(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))

        scroll_frame.bind("<Configure>", update_scroll)

        def update_student(student):
            win = Toplevel(framep)
            win.geometry("500x450")
            win.title("Update Student")
            win.configure(bg="#546175")

            Label(win, text="Update Details", bg="#546175", font=("italic", 18, "bold italic")).pack(pady=10)
            Label(win, text=f"Student ID: {student[0]}", bg="#546175", font=("italic", 12, "bold")).pack(pady=5)

            Label(win, text="Name:", bg="#546175", font=("italic", 12, "bold")).pack()
            name_entry = Entry(win, font=("italic", 12))
            name_entry.pack()
            name_entry.insert(0, student[1])

            Label(win, text="Age:", bg="#546175", font=("italic", 12, "bold")).pack()
            age_entry = Entry(win, font=("italic", 12))
            age_entry.pack()
            age_entry.insert(0, student[2])

            Label(win, text="Address:", bg="#546175", font=("italic", 12, "bold")).pack()
            address_entry = Entry(win, font=("italic", 12))
            address_entry.pack()
            address_entry.insert(0, student[3])

            Label(win, text="Contact:", bg="#546175", font=("italic", 12, "bold")).pack()
            contact_entry = Entry(win, font=("italic", 12))
            contact_entry.pack()
            contact_entry.insert(0, student[4])

            Label(win, text="Level:", bg="#546175", font=("italic", 12, "bold")).pack()

            level_combo = ttk.Combobox(win, values=("11", "12", "BCA", "BBS", "BIT", "CSIT", "BBA"), state="readonly", font=("italic", 12))
            level_combo.pack()
            level_combo.set(student[5])

            def save_update():
                new_name = name_entry.get().strip()
                new_age = age_entry.get().strip()
                new_address = address_entry.get().strip()
                new_contact = contact_entry.get().strip()
                new_level = level_combo.get().strip()

                if not new_name or not new_age or not new_address or not new_contact or not new_level:
                    messagebox.showwarning("Warning", "Please fill up all details", parent=win)
                    return

                try:
                    cursor.execute("""
                        UPDATE student
                        SET Name = ?, AGE = ?, ADDRESS = ?, CONTACT = ?, Level = ?
                        WHERE id = ?
                    """, (new_name, new_age, new_address, new_contact, new_level, student[0]))

                    conection.commit()

                    messagebox.showinfo("Success", "Student details updated successfully", parent=win)

                    win.destroy()
                    sea()

                except Exception as e:
                    messagebox.showerror("Database Error", str(e), parent=win)

            Button(win, text="Save Changes", font=("italic", 12, "bold"), command=save_update).pack(pady=20)

        def sea():
            for widget in scroll_frame.winfo_children():
                widget.destroy()

            st = nameE.get().strip()

            if not st:
                messagebox.showwarning("Warning", "Please enter student name", parent=framep)
                return
            cursor.execute("""
                SELECT id, Name, AGE, ADDRESS, CONTACT, Level
                FROM student
                WHERE Name LIKE ?
            """, (f"%{st}%",))

            rows = cursor.fetchall()

            if not rows:
                messagebox.showinfo("Not Found", "Student Not Found", parent=framep)
                return

            Label(scroll_frame, text="Choose Student", bg="lightgray", font=("italic", 12, "bold italic")).pack(pady=10)

            for student in rows:
                student_text = (
                    f"ID: {student[0]}    "
                    f"Name: {student[1]}    "
                    f"Age: {student[2]}    "
                    f"Address: {student[3]}    "
                    f"Contact: {student[4]}    "
                    f"Level: {student[5]}"
                )

                d1 = Label(
                    scroll_frame,
                    text=student_text,
                    font=("italic", 10, "bold italic"),
                    bg="white",
                    borderwidth=2,
                    relief="solid",
                    anchor="w",
                    justify="left",
                    padx=10,
                    pady=10,
                    cursor="hand2"
                )

                d1.pack(fill="x", padx=10, pady=5)
                d1.bind("<Button-1>", lambda event, s=student: update_student(s))

            update_scroll()

        search = Button(framep, command=sea, text="Search", font=("italic", 10, "bold italic"))
        search.place(x=340, y=40)

    def backh():
        nonlocal framep

        if framep is not None and framep.winfo_exists():
            framep.destroy()
            framep = None

    update = Button(studentwin, text="Update Data", font=("italic", 15, "bold italic"), command=updates)
    update.place(x=10, y=10)

    back = Button(studentwin, text="Back", font=("italic", 15, "bold italic"), command=backh)
    back.place(x=10, y=130)

    def add():
        nextwin = Toplevel(studentwin)
        nextwin.state("zoomed")
        nextwin.title("Add Student")

        img = Image.open("icon1.png")
        img = ImageTk.PhotoImage(img)
        nextwin.iconphoto(False, img)

        add_student = Label(nextwin, text="Add Student", font=("italic", 20, "bold"))
        add_student.place(y=10, x=10)

        name = Label(nextwin, text="Name : ", font=("italic", 15, "bold italic"))
        name.place(y=50, x=10)

        namee = Entry(nextwin, font=("italic", 15, "bold italic"))
        namee.place(y=50, x=90)

        age = Label(nextwin, text="Age : ", font=("italic", 15, "bold italic"))
        age.place(y=50, x=320)

        agee = Entry(nextwin, font=("italic", 15, "bold italic"))
        agee.place(y=50, x=390, width=80)

        Level = Label(nextwin, text="Level : ", font=("italic", 15, "bold italic"))
        Level.place(y=50, x=530)

        Levelc = ttk.Combobox(nextwin, font=("italic", 15, "bold italic"), state="readonly")
        Levelc.place(y=50, x=660, width=150)
        Levelc["values"] = ("11", "12", "BCA", "BBS", "BIT", "CSIT", "BBA")
        Levelc.current(2)

        address = Label(nextwin, text="Address :", font=("italic", 15, "bold italic"))
        address.place(y=50, x=840)

        addressE = Entry(nextwin, font=("italic", 15, "bold italic"))
        addressE.place(y=50, x=940)

        Contact = Label(nextwin, text="Contact :", font=("italic", 15, "bold italic"))
        Contact.place(y=90, x=10)

        ContactE = Entry(nextwin, font=("italic", 15, "bold italic"))
        ContactE.place(y=90, x=110)

        def submit1():
            Name = namee.get().strip()
            Age = agee.get().strip()
            contact = ContactE.get().strip()
            address_value = addressE.get().strip()
            Level_value = Levelc.get().strip()

            if not Name or not Age or not contact or not address_value or not Level_value:
                messagebox.showwarning("Warning", "Please Fill Up All Details", parent=nextwin)
                return

            try:
                cursor.execute("""
                    INSERT INTO student
                    (Name, AGE, ADDRESS, CONTACT, Level)
                    VALUES (?, ?, ?, ?, ?)
                """, (Name, Age, address_value, contact, Level_value))

                conection.commit()

                messagebox.showinfo("Saved", f"Student {Name} has been saved successfully", parent=nextwin)

                namee.delete(0, END)
                agee.delete(0, END)
                addressE.delete(0, END)
                ContactE.delete(0, END)
                Levelc.current(2)

            except Exception as e:
                messagebox.showerror("Database Error", str(e), parent=nextwin)

        submit = Button(nextwin, text="Submit", font=("italic", 10, "bold italic"), command=submit1)
        submit.place(y=90, x=350)

    addst = Button(studentwin, text="Add Students", command=add, font=("italic", 15, "bold italic"))
    addst.place(x=10, y=70)

    studentwin.resizable(False, False)


student = Button(left_frame, text="🧑‍🎓 Student", font=("Segoe UI", 15, "bold"), width=35, height=3, cursor="hand2", relief="raised", command=students)
student.place(y=290, x=15, width=250, height=60)
def teacher():
    new = Toplevel(root)
    new.title("Second Window")
    khol = Image.open('icon1.png') 
    photo = ImageTk.PhotoImage(khol)
    new.iconphoto(False,photo)
    new.state("zoomed")
    text = Label(new,text = "Search For Techer's Details",font=("Segoe UI", 15, "bold"))
    text.place(x = 500,y = 10)
    entry = Entry(new,font=("Segoe UI", 15, "bold"))
    entry.place(x =370,y = 50)
    name = Label(new,text ="Enter Name :",font=("Segoe UI", 15, "bold"))
    name.place(x = 200,y = 50)
    search = Button(new,text="Search ",font=("Segoe UI", 15, "bold"),width = 10,cursor="hand2",relief="raised")
    search.place(x = 630,y=45,height = 35,width=150)
    rightframe = Frame(new,bg='black',width = 200)
    rightframe.pack(fill=Y,side = RIGHT,padx = 10,pady = 10)
    line2 = Label (new,bg="black",)
    line2.place(y = 100, width =1100,height = 1,)
    def adteacher():
        text = Label(new,text = "Enter Teacher's Details : ",font=("Segoe UI", 15, "bold"))
        text.place(x =500,y= 115 )
        name = Label(new,text = 'Name : ',font=("Segoe UI", 15, "bold"))
        name.place(x = 10,y = 170)
        nameentry = Entry(new,font=("Segoe UI", 15, "bold"))
        nameentry.place(x = 90,y=170)
        age = Label(new,text = "Age : ",font=("Segoe UI", 15, "bold"))
        age.place(x = 350,y=170)
        ageentry = Entry(new,font=("Segoe UI", 15, "bold"))
        ageentry.place(x = 450,y = 170,width = 100)
        subject = Label(new,text = "Faculty : ",font=("Segoe UI", 15, "bold"))
        subject.place(x = 600,y=170)
        combo = ttk.Combobox(new,state='readonly',font=("Segoe UI", 15, "bold"))
        combo.place(x = 700,y=170)
        combo["values"] = ("11", "12", "BCA", "BBS", "BIT", "CSIT", "BBA")
        combo.current(0)
        contact = Label(new,text = "Contact : ",font=("Segoe UI", 15, "bold"))
        contact.place(x = 10 , y=250 )
        contactentry = Entry(new,font=("Segoe UI", 15, "bold"))
        contactentry.place(x = 120,y = 250)
        address = Label(new,text = "Address : ",font=("Segoe UI", 15, "bold"))
        address.place(x =380,y=250 )
        addressentry = Entry(new,font=("Segoe UI", 15, "bold"))
        addressentry.place(x =500,y= 250)
        def save():
            cursor.execute("""
CREATE TABLE IF NOT EXISTS teacher(
id integer primary key AUTOINCREMENT ,
Name TEXT NOT NULL,
AGE INTEGER ,
ADDRESS TEXT NOT NULL ,
CONTACT INTEGER NOT NULL,
Level Text not null)
""")

            conection.commit()
            Name = nameentry.get().strip()
            Age = ageentry.get().strip()
            contact = contactentry.get().strip()
            address = addressentry.get().strip()
            Level = combo.get().strip()
            
            if not Name or not Age or not contact or not address or not Level:
                            messagebox.showwarning("Warning", "Please Fill Up All Details", parent=new)
                            return
            try:
                            cursor.execute("""
                                INSERT INTO teacher
                                (Name, AGE, ADDRESS, CONTACT, Level)
                                VALUES (?, ?, ?, ?, ?)
                            """, (Name, Age, address, contact, Level))
            
                            conection.commit()
            
                            messagebox.showinfo("Saved", f"Sir/Mam {Name} has been saved successfully", parent=new)
            except Exception as e:
                        messagebox.showerror("Sorry not available", str(e), parent=new)
        
        save =Button(new,text = "Save",font=("Segoe UI", 15, "bold"),width = 15,command = save)
        save.place(x = 10 , y = 300)

    addteacher = Button(rightframe,text="Add Teacher",command = adteacher,font=("Segoe UI", 15, "bold"),height=1,bg="#729EE0",width =13,cursor="hand2",relief="raised")
    addteacher.place(x = 15 ,y=10)
teacher = Button(left_frame,text = "Teacher Section",font=("Segoe UI", 15, "bold"),width = 35,height = 3,cursor="hand2",relief="raised",command = teacher);teacher.place(y=390,x = 15,width = 250,height = 60)
attendance = Button(left_frame,text = "✅ Attendance",font=("Segoe UI", 15, "bold"),width = 35,height = 3,cursor="hand2",relief="raised");attendance.place(y=490,x = 15,width = 250,height = 60)
root.mainloop()
conection.close()
name = 'samir'
var = 'hello world'