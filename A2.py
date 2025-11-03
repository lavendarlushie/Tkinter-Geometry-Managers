from tkinter import *
root=Tk()
root.title("Login App")
root.geometry("400x400")

frame=Frame(master=root, relief=SUNKEN, borderwidth=2,height=200,width=360)

lbl1=Label(master=frame, text="Full Name",bg="LightBlue",fg="Black",width=12)
lbl2=Label(master=frame, text="Email Id",bg="LightBlue",fg="Black",width=12)
lbl3=Label(master=frame, text="Password",bg="LightBlue",fg="Black",width=12)

name_entry=Entry(frame)
email_entry=Entry(frame)
password_entry=Entry(frame, show="*")

def display():
    name=name_entry.get()
    greet="Hey "+name
    message=" \n Congratulations! for your new account."
    textbox.insert(END, greet)
    textbox.insert(END, message)
    
textbox=Text(bg="LightYellow",fg="Black")
btn=Button(text="Create Account",bg="Green",fg="White",command=display)

frame.place(x=20,y=0)
lbl1.place(x=20,y=20)
name_entry.place(x=150,y=20)
lbl2.place(x=20,y=80)
email_entry.place(x=150,y=80)
lbl3.place(x=20,y=140)
password_entry.place(x=150,y=140)
btn.place(x=130,y=210)
textbox.place(y=250)

root.mainloop()