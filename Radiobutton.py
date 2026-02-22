from tkinter import*
import tkinter. messagebox as tmsg
root=Tk()
def order():
    tmsg.showinfo("order recived!",f"We Have  Recived Your Order For {var.get()}. Thanks For Ordering")
    if var.get()=="Samosha":
        tmsg.showinfo("tere baap ka hotel","please pay  10rs only")
    elif var.get()=="Dosa":
        tmsg.showinfo("tere baap ka hotel","please pay  170rs only")
    elif var.get()=="Water":
        tmsg.showinfo("tere baap ka hotel","please pay  20rs only") 
    else:
        tmsg.showinfo("tere baap ka hotel","please pay  100rs only")   
var=StringVar()
root.title("RADIO BUTTON")
var.set("vivek")
Label(root,text="what would you like  to have sir?",font="arrival 18 bold",justify="left").pack(anchor="w")
radio=Radiobutton(root,text="Dosa",padx=14,variable=var,value="Dosa").pack(anchor="w")
radio=Radiobutton(root,text="Idly",padx=14,variable=var,value="Idly").pack(anchor="w")
radio=Radiobutton(root,text="Paratha",padx=14,variable=var,value="Paratha").pack(anchor="w")
radio=Radiobutton(root,text="Sambher",padx=14,variable=var,value="Sambhar").pack(anchor="w")
# 33333
radio=Radiobutton(root,text="Samosha",padx=14,variable=var,value="Samosha").pack(anchor="w")
radio=Radiobutton(root,text="Tea",padx=14,variable=var,value="Tea").pack(anchor="w")
radio=Radiobutton(root,text="Coffee",padx=14,variable=var,value="Coffee").pack(anchor="w")
radio=Radiobutton(root,text="Grean tea",padx=14,variable=var,value="Grean tea").pack(anchor="w")
# RADIO 
radio=Radiobutton(root,text="Coldrinks",padx=14,variable=var,value="Coldrinks").pack(anchor="w")
radio=Radiobutton(root,text="Ice - cream",padx=14,variable=var,value="Ice- cream").pack(anchor="w")
radio=Radiobutton(root,text="Juice",padx=14,variable=var,value="Juice").pack(anchor="w")
radio=Radiobutton(root,text="Water",padx=14,variable=var,value="Water").pack(anchor="w")             

Button(text="order now",command=order).pack()
root.mainloop()