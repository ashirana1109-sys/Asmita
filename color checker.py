from tkinter import *
from tkinter import colorchooser

def choose_color():
    selected_color=colorchooser.askcolor()
    if selected_color[1]:
        root.configure(bg=selected_color[1])


root=Tk()
root.geometry("400x250")

Button(root,text="choose color",command=choose_color).pack(pady=100)
root.mainloop()

root.mainloop()