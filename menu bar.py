from tkinter import *
from tkinter import messagebox

def new_file():
    messagebox.showinfo("new","new file created")

root=Tk()
root.geometry("400x250")

menu_bar=Menu(root)

file_menu=Menu(menu_bar,tearoff=0)
file_menu.add_command(label="new",command=new_file )
file_menu.add_command(label="open")
file_menu.add_separator()
file_menu.add_command(label="exit",command=root.destroy)

menu_bar.add_cascade(label="file",menu=file_menu)
edit_menu=Menu(menu_bar,tearoff=0)
edit_menu.add_command(label="copy")
edit_menu.add_command(label="paste")

menu_bar.add_cascade(label="edit",menu=edit_menu)
root.config(menu=menu_bar)


root.config(menu=menu_bar)
root.mainloop()