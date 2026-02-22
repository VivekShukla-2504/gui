from tkinter import*
from tkinter.messagebox import showinfo

from tkinter.filedialog import askopenfilename, asksaveasfilename
import os
def newfile():
    global file
    root.title("untitled - notepad")
    file=None
    TextArea.delete(1.0,END)
def openfile():
    global file
    file= askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
    if file=="":
        file=None
    else:
        root.title(os.path.basename(file)+"- Notepad")
        TextArea.delete(1.0,END)
        f=open(file,"r")
        TextArea.insert(1.0,f.read())
        f.close()

def save():
    global file
    if file==None:
        file=asksaveasfilename(initialfile='untitled.txt',defaultextension="txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
        if file=="":
            file= None
        else:
            f=open(file,"w")
            f.write(TextArea.get(1.0,END))
            f.close()
            root.title(os.path.basename(file)+"- Notepad")
            print("file saved")
    else:
        #save the file
        f=open(file,"w")
        f.write(TextArea.get(1.0,END))
        f.close()

def exit():
    root.destroy()

def cut():
    TextArea.event_generate(("<<Cut>>"))
def copy():
    TextArea.event_generate(("<<Copy>>"))

def paste():
    TextArea.event_generate(("<<Paste>>"))

def about():
    showinfo("Notepad","this Notepad is developed by vivek shukla")
if __name__=='__main__':
    
  root=Tk()
  
  root.iconbitmap("9.png")
  root.title("untitled - Notepad")
  root.configure(background="white")# color---lightgoldenrod1
  root.geometry("988x676")
  
  #Add text area
  TextArea=Text(root,font="lucida 13 bold italic")
  file=None
  TextArea.pack(expand=True,fill=BOTH)
  #lets create a menubar
  menubar=Menu(root)
  #file menu starts
  filemenu=Menu(menubar,tearoff=0)
  # to open new file
  filemenu.add_command(label="New",command=newfile)
  # to open already existing file
  filemenu.add_command(label="Open",command=openfile)
  filemenu.add_separator()
  filemenu.add_command(label="Save",command=save)
  filemenu.add_command(label="Exit",command=exit)
  menubar.add_cascade(label="File",menu=filemenu)
  #file menu ends

  #edit menu starts
  editmenu=Menu(menubar,tearoff=0)
  # to give a features of cut ,copy and paste
  editmenu.add_command(label="cut",command=cut)
  
  editmenu.add_command(label="copy",command=copy)
  
  editmenu.add_command(label="Paste",command=paste)

  menubar.add_cascade(label="Edit",menu=editmenu)
  #editmenu ends
  # help menu starts
  helpmenu=Menu(menubar,tearoff=0)
  helpmenu.add_command(label="About Notepad",command=about) 
  menubar.add_cascade(label="Help",menu=helpmenu) 
 
  root.config(menu=menubar)
 # adding scroll bar
  
  
  scroll=Scrollbar(TextArea,bg="powder blue")
  scroll.pack(side="right",fill=Y)
  scroll.config(command=TextArea.yview)
  TextArea.config(yscrollcommand=scroll.set)
 # Button(text="close",command=root.destroy).pack()

  root.mainloop()
  
  """m1=Menu(mainmenu,tearoff=0)
  m1.add_command(label="New                                    Ctrl+N",command=myfunc             )
#m1.add_command(label="New File...                           Ctrl+Alt+Windows+N ",command=myfunc)
  m1.add_command(label="New Window                            Ctrl+Shift+N",command=myfunc       )


  m1.add_command(label="Open...                                 Ctrl+O ",command=myfunc)

  m1.add_command(label="Save                                  Ctrl+S",command=myfunc)
  m1.add_command(label="Save As...                            Ctrl+Shift+S",command=myfunc)
#m1.add_command(label="Save All..     Ctrl+K S ",command=myfunc)

  m1.add_separator()
  m1.add_command(label="Page Setup...                             ",command=myfunc)
  m1.add_command(label="Print...                                 Ctrl+P ",command=myfunc)
  m1.add_separator()

  m1.add_command(label="Exit   ",command=quit)"""

