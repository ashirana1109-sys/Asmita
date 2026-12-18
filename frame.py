from tkinter import *
root=Tk()
root.geometry("500x600")

# top frame
top_frame=Frame(root,bg="lightblue",height=100)
top_frame.pack(fill="x")


# bottom frame
botton_frame=Frame(root,bg="lightgreen")
botton_frame.pack(fill="both",expand=True)


# label
label=Label(top_frame,text="header section",bg="lightblue",font=("Arial",20))
label.place(x=50,y=50)

Button(botton_frame,text="Button 1").pack(pady=20)
Button(botton_frame,text="Button 1").pack(pady=20)


root.mainloop()