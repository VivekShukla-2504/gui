from tkinter import*

from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename, asksaveasfilename
root=Tk()
import os
root.iconbitmap("9.png")
root.title("Visual Studio Code")
def newfile():
    global file
    root.title("untitled - visual studio code")
    file=None
    TextArea.delete(1.0,END)
def openfile():
    global file
    file= askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
    if file=="":
        file=None
    else:
        root.title(os.path.basename(file)+"- visual")
        TextArea.delete(1.0,END)
        f=open(file,"r")
        TextArea.insert(1.0,f.read())
        f.close()

def save():
    global file
    if file==None:
        file=asksaveasfilename(initialfile='untitled.txt',defaultextension=",txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
        if file=="":
            file= None
        else:
            f=open(file,"w")
            f.write(TextArea.get(1.0,END))
            f.close()
            root.title(os.path.basename(file)+"- visual")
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
    showinfo("Notepad","Notepad by vivek")
def myfunc():
    pass
TextArea=Text(root,font="lucida 13 bold italic")
file=None
TextArea.pack(expand=True,fill=BOTH)
mainmenu=Menu(root)
m1=Menu(mainmenu,tearoff=0)
m1.add_command(label="New Text file                                   Ctrl+N",command=newfile             )
m1.add_command(label="New File...                           Ctrl+Alt+Windows+N ",command=newfile)
m1.add_command(label="New Window                            Ctrl+Shift+N",command=myfunc       )


m1.add_separator()
m1.add_command(label="Open File...                                 Ctrl+O ",command=openfile)

m1.add_command(label="Open Folder...                                 Ctrl+KCtrl+O ",command=myfunc)
m1.add_command(label="Open Workspace From File...                               ",command=myfunc)

m1.add_command(label="Open Recent...                                    ",command=myfunc)

m1.add_separator()
m1.add_command(label="Add Folder To Workspace...                               ",command=myfunc)

m1.add_command(label="Save Workspace as...                                 ",command=myfunc)
m1.add_command(label="Duplicate Workspace ...                               ",command=myfunc)

m1.add_separator()

m1.add_command(label="Save                                  Ctrl+S",command=save)
m1.add_command(label="Save As...                            Ctrl+Shift+S",command=myfunc)
m1.add_command(label="Save All..                             Ctrl+K S ",command=myfunc)

m1.add_separator()
m1.add_command(label="Auto save...                             ",command=myfunc)
m1.add_command(label="Preferences...                                 Ctrl+P ",command=myfunc)
m1.add_separator()
m1.add_command(label="Revert File...                             ",command=myfunc)
m1.add_command(label="Close Editor...                                 Ctrl+F4 ",command=myfunc)

m1.add_command(label="Close Folder...                                 Ctrl+KF ",command=myfunc)
m1.add_command(label="close Window...                                 ALT+F4 ",command=myfunc)
m1.add_separator()

m1.add_command(label="Exit   ",command=quit)

mainmenu.add_cascade(label="File",menu=m1)
root.config(menu=mainmenu)
mainmen=Menu(root)
m2=Menu(mainmen,tearoff=0)
m2.add_command(label="New Text file                                   Ctrl+N",command=newfile             )
m2.add_command(label="New File...                           Ctrl+Alt+Windows+N ",command=newfile)
m2.add_command(label="New Window                            Ctrl+Shift+N",command=myfunc       )


m2.add_separator()
m2.add_command(label="Open File...                                 Ctrl+O ",command=openfile)

m2.add_command(label="Open Folder...                                 Ctrl+KCtrl+O ",command=myfunc)
m2.add_command(label="Open Workspace From File...                               ",command=myfunc)

m2.add_command(label="Open Recent...                                    ",command=myfunc)

m2.add_separator()
m2.add_command(label="Add Folder To Workspace...                               ",command=myfunc)

m2.add_command(label="Save Workspace as...                                 ",command=myfunc)
m2.add_command(label="Duplicate Workspace ...                               ",command=myfunc)

m2.add_separator()

m2.add_command(label="Save                                  Ctrl+S",command=save)
m2.add_command(label="Save As...                            Ctrl+Shift+S",command=myfunc)
m2.add_command(label="Save All..                             Ctrl+K S ",command=myfunc)

m2.add_separator()
m2.add_command(label="Auto save...                             ",command=myfunc)
m2.add_command(label="Preferences...                                 Ctrl+P ",command=myfunc)
m2.add_separator()
m2.add_command(label="Revert File...                             ",command=myfunc)
m2.add_command(label="Close Editor...                                 Ctrl+F4 ",command=myfunc)

m2.add_command(label="Close Folder...                                 Ctrl+KF ",command=myfunc)
m2.add_command(label="close Window...                                 ALT+F4 ",command=myfunc)
m2.add_separator()

m2.add_command(label="Exit   ",command=quit)

mainmen.add_cascade(label="Edit",menu=m2)
#root.config(menu=mainmen)


root.mainloop()