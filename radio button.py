from tkinter import *

def show_gender():
    result.config(text=F"selected:{gender_var.get()}")


root=Tk()
root.geometry("400x300")
root.resizable(0,0)


gender_var=StringVar(value="gender")

Radiobutton(root,text="male",variable=gender_var,value="male").pack()
Radiobutton(root,text="female",variable=gender_var,value="female").pack()

Button(root,text="submit",command=show_gender).pack()
result=Label(root,text="")
result.pack()



root.mainloop()