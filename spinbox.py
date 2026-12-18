from tkinter import *


root=Tk()
root.geometry("400x250")
spinbox=Spinbox(root,from_=1,to=100)
spinbox.pack(pady=40)

root.mainloop()