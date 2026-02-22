from tkinter import *

root =Tk()
root.geometry("655x333")

def how():
    print("Hello tkinter Buttons")

def are():
    print(" My Name Is Vivek Shukla")
def you():
    print("I am from UP(balrampur)")
def replit():
    print("compile+interpreter")
f1= Frame(root, borderwidth=8, bg="grey", relief=SUNKEN)
f1.pack(side=LEFT, anchor="nw")

b1 = Button(f1, fg="red", text="Intro",font="Helvetica 8 bold",command=how)
b1.pack(side=LEFT, padx=23)

b2 = Button(f1, fg="red", text="Tell me name now", command=are)
b2.pack(side=LEFT, padx=23)

b3 = Button(f1, fg="red", text="Print your location",command=you)
b3.pack(side=LEFT, padx=23)

b4 = Button(f1, fg="red", text="Print about replit",command=replit)
b4.pack(side=LEFT, padx=23)
root.mainloop()