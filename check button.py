from tkinter import *


def submit():
    print("python",python_var.get())
    print("java",java_var.get())


root=Tk()
root.geometry("400x300")
python_var=IntVar()
java_var=IntVar()

Checkbutton(root,text="python",font=("Arial",20),variable=python_var).pack()

Checkbutton(root,text="java",font=("Arial",20),variable=java_var).pack()

Button(root,text="submit",font=("Arial",20),command=submit).pack()


root.mainloop()