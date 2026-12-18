from tkinter import *
root=Tk()
root.geometry("500x500")
root.resizable(0,0)


username=Label(root,text="username",font=("Arial",20))
username.grid(row=0,column=0)


username_entry=Entry(root,font=("Arial",20))
username_entry.grid(row=0,column=1)

password=Label(root,text="password",font=("Arial",20))
password.grid(row=1,column=0)

username_entry=Entry(root,font=("Arial",20))
username_entry.grid(row=1,column=1)


submit_btn=Button(root,text="submit",font=("Arial",20),bg="blue",fg="white")
submit_btn.grid(row=2,column=1)

root.mainloop()