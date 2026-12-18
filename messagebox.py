import tkinter as tk
from tkinter import messagebox

def show_message():
    messagebox.showinfo("Success", "Form submitted successfully")

root = tk.Tk()
root.geometry("400x250")

tk.Button(
    root,
    text="Submit",
    command=show_message
).pack(pady=70)

root.mainloop()


import tkinter as tk
from tkinter import messagebox

def show_message():
    messagebox.showwarning("Warning", "Please check your details")

root = tk.Tk()
root.geometry("400x250")

tk.Button(
    root,
    text="Submit",
    command=show_message
).pack(pady=70)

root.mainloop()


import tkinter as tk
from tkinter import messagebox

def show_message():
    messagebox.showerror("Error", "Something went wrong")

root = tk.Tk()
root.geometry("400x250")

tk.Button(
    root,
    text="Submit",
    command=show_message
).pack(pady=70)

root.mainloop()


import tkinter as tk
from tkinter import messagebox

def show_message():
    messagebox.askyesno("Confirmation", "Do you want to submit the form?")

root = tk.Tk()
root.geometry("400x250")

tk.Button(
    root,
    text="Submit",
    command=show_message
).pack(pady=70)

root.mainloop()


import tkinter as tk
from tkinter import messagebox

def show_message():
    messagebox.askokcancel("Confirmation", "Do you want to continue?")

root = tk.Tk()
root.geometry("400x250")

tk.Button(
    root,
    text="Submit",
    command=show_message
).pack(pady=70)

root.mainloop()


