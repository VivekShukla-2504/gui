from tkinter import *
root=Tk()
h=[]
w=[]
#def getval(event):
 #   root.geometry(f"{int(heightval.get())}x{int(widthval.get())}")
f1=Frame(root,height=800,width=200)
Label(f1,text="height").grid()
Label(f1,text="width").grid()
heightval=IntVar()
widthval=IntVar()
Entry(f1,textvariable=heightval).grid(row=0,column=1)
Entry(f1,textvariable=widthval).grid(row=1,column=1)
b1=Button(f1,text="submit").grid(row=2)
#b1.bind('<Button>',getval)
#b1.grid(row=2)
root.geometry(f"{heightval.get()}x{widthval.get()}")
f1.grid()