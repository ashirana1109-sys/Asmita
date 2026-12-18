from tkinter import *


def show_course():
    selected_index=course_list.curselection()
    if selected_index:
        course=course_list.get(selected_index)
        result.config(text=F"slected course is :{course}")

root=Tk()
root.geometry("600x600")
root.resizable(0,0)

course_list=Listbox(root,font=("Arial",20))
courses=["python","java","mean stack","mern stack","Ai/ml","cybersecurity"]

for course in courses:
    course_list.insert(END,course)

course_list.pack(pady=20)
Button(root,text="select",command=show_course).pack()
result=Label(text="",font=("Arial",14))
result.pack(pady=20)

root.mainloop()