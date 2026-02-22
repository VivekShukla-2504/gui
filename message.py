

from tkinter import*
import tkinter .messagebox as tmsg
root=Tk()
root.title("visual studio code")
def myfunc():
    print("vivek")
def help():
    print("vievk will be help you")
    tmsg.showinfo("help","vivek will be  help u")
    #print(a) <- if u print a by default  print ok
def rate():
    print("rate us")
    a=tmsg.askquestion("was your experiance good?","u used this gui... was your experiance good?")
    print (a)
    if a=="yes":
        msg="great. rate us on appstore please "
    else:
        msg="tell us what went wrong. we  will call u soon"
    tmsg.showinfo("experience",msg)
def divya():
    ans=tmsg.askretrycancel("divya se dosti kar lo","sorry divya 👩👩 🤏[nahi banegi aapki dost")
    if ans:
        print("retry karne per bhi kuch nahin hoga ")
    else:
        print("bahut achcha kiya bhai warna pit jata")
mainmenu=Menu(root)
m1=Menu(mainmenu)                               
m1.add_command(label="New Text File           Ctrl+N",command=myfunc)
m1.add_separator()
m1.add_command(label="Exit   ",command=quit)
root.config(menu=mainmenu)
mainmenu.add_cascade(label="File",menu=m1)

m1=Menu(mainmenu,tearoff=0)
m1.add_command(label="help",command=help)
m1.add_command(label="rate us",command=rate)
m1.add_command(label="divya se",command=divya)
root.config(menu=mainmenu)

mainmenu.add_cascade(label="help",menu=m1)
root.mainloop()