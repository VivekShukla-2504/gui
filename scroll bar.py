#this program for  creating a list 
from tkinter import*
#import tkinter .messagebox as tmsg 
root=Tk()
root.geometry("744x676")
root.title("scroll bar")
# for connecting scroll bar to a widget
#1. widget (yscrollcommand=scrollbar.set)
#2 scrollbar.config(command=widget.yview)
scrollbar=Scrollbar(root,bg="powder blue")
scrollbar.pack(side="right",fill=Y)

listbox=Listbox(root,yscrollcommand=scrollbar.set)
for i in range(344):
    listbox.insert(END,f"item {i}")
listbox.pack(fill=X)
scrollbar.config(command=listbox.yview)
root.mainloop()