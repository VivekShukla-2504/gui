from tkinter import*
root=Tk()
def update():
    print("updating window")
    root.geometry(f"{width.get()}x{height.get()}")
width=StringVar()
root.geometry("566x768")
height=StringVar()
Label(root,text="width").grid(row=1,column=2)
Label(root,text="height").grid(row=2,column=2)
Entry(root,textvariable=width).grid(row=1,column=4)
Entry(root,textvariable=height).grid(row=2,column=4)
button=Button(root,text="apply",command=update).grid(row=5,column=6)
root.mainloop()