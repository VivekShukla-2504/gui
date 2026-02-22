from tkinter import*
root=Tk()
root.title("calculator-vivek shukla")
root.iconbitmap("9.png")
root.configure(background="white")#change back ground
width=root.winfo_screenwidth()
height=root.winfo_screenheight()
print(f"{width}X{height}")


Button(text="close",command=root.destroy).pack()# detroy window
mainmenu=Menu(root)
m1=Menu(mainmenu)                               
m1.add_command(label="New Text File           Ctrl+N")#,command=myfunc)
m1.add_separator()
m1.add_command(label="Exit   ",command=quit)
root.config(menu=mainmenu)
mainmenu.add_cascade(label="File",menu=m1,background="black")
mainmenu.configure(background="black",bg="powder blue")
root.mainloop()