from tkinter import *
root=Tk()
root.geometry("600x500")
root.resizable(0,0)


username=Label(root,text="username",font=("Arial",20))
username.place(x=50,y=50)


username_entry=Entry(root,font=("Arial",20))
username_entry.place(x=180,y=50)

password=Label(root,text="password",font=("Arial",20))
password.place(x=50,y=100)

password_entry=Entry(root,font=("Arial",20))
password_entry.place(x=180,y=100)


submit_btn=Button(root,text="submit",font=("Arial",20),bg="blue",fg="white")
submit_btn.place(x=180,y=150)

root.mainloop()