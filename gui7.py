from tkinter import*
root=Tk()
root.geometry("455x455")
root.title("vivek ki gui")
Label(root,text="vivek ji",bg="powder blue").pack()
Button(root,text="shukla",borderwidth=3,bg="powder blue",relief=SUNKEN).pack()
vivek=Canvas(root,width=500,height=400)
vivek.pack()

vivek.create_line(800,500,80,77,fill="red")
vivek.create_rectangle(800,500,80,77,fill="powder blue")
#Button(vivek,text="shuk",borderwidth=3,bg="powder blue",relief=SUNKEN).pack()
root.mainloop()