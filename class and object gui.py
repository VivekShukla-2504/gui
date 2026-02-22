from tkinter import*
class Gui(Tk):
    def __init__(self):#self behave like root
        super().__init__()
        self.geometry("457x568")
    def statusbar(self):
        self.var=StringVar()
        self.var.set("ready")
        self.status=Label(self,textvariable=self.var,relief=SUNKEN,anchor="w")
        self.status.pack(side=BOTTOM,fill=X)
    def click(self):
        print("Button clicked")
    def createbutton(self,inputtext):
        Button(text=inputtext,command=self.click).pack()#click is a command
""" def Entry(self):
        self.var=StringVar()
        self.var.set("0")
        self.geometry("457x568")
        self.width=StringVar()

        self.height=StringVar()
        Label(self,text="width").pack(side="left")
    
        Entry(self,textvariable=self.width).pack(side="left")
        Label(self,text="height").pack(side="left")
        Entry(self,textvariable=self.height).pack(side="left")
    def  button(self,inptext):
         Button(text=inptext,command=self.update).pack()  
    def update(self):
      self.width=StringVar()
      self.height=StringVar()
      print("updating window")
      self.geometry(f"{self.width.get()}x{self.height.get()}") 
"""
# create main function
if __name__=='__main__':
    window=Gui()
    window.statusbar()
   
    window.createbutton("click me")
    window.mainloop()
