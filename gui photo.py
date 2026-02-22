from tkinter import *
from PIL  import ImageTk,Image
root=Tk()
root.title("vivek ka gui")
photo=PhotoImage(file="1.png")
#photo=ImageTk.PhotoImagemage(image)
l=Label(image=photo)
l.pack()
root.mainloop()