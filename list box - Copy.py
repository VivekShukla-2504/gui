#this program for  creating a list 
from tkinter import*
import tkinter .messagebox as tmsg 
root=Tk()
root.geometry("744x676")
root.title("list box")
def item():
    global i
    #if i<=15:
    vivek.insert(ACTIVE,f"{i}")
    tmsg.showinfo("bsdk",f"bsdk  {i} insert  hoega #only for other guys ")
    i+=1
i=1
vivek=Listbox(root)
vivek.pack()
vivek.insert(END,"first item of our listbox ")
Button(root,text="Add Item",command=item).pack()

root.mainloop()