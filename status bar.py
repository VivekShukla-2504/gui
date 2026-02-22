from tkinter import*
root=Tk()
def updates():
    stabar.set("busy..")
    sbar.update()
    import time
    time.sleep(2)
    stabar.set("ready now")
root.geometry("566x768")
stabar=StringVar()
stabar.set("ready")
sbar=Label(root,textvariable=stabar,relief=SUNKEN,anchor="w")
sbar.pack(side=BOTTOM,fill=X)
Button(root,text="upload",command=updates).pack()


root.mainloop()