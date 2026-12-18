from tkinter import *


def hello():
    print("button clicked")


root=Tk()
root.title("my first window")
root.geometry("500x500")
root.resizable(0,0)

root.configure(bg="lightblue")


label=Label(root,text="welcome",bg="black",fg="white",font=("Arial",20))
label.pack()

btn=Button(root,text="submit",font=("Arial",20),command=hello)
btn.pack()

etry=Entry(root)
etry.pack()


text=Text(root,height=5,width=30)
text.pack()

root.mainloop()