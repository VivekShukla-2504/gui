from tkinter import *
import tkinter .messagebox as tmsg
root=Tk()

root.geometry("484x444")
root.title("slider tutorial")
def rate():
   
    print(f"we have credited  {myslider.get()}  dollars to your bank account")
     
    tmsg.showinfo("amount credited!",f"we have credited  {myslider.get()}  dollars  to your bank account")
     #print(f"we have credited  {myslider.get()}  dollars  to your bank account")
    
Label(root,text="would u like doller $ ?",bg="white").pack()
myslider=Scale(root,from_=0,to=10,orient="horizontal",tickinterval=2)
#myslider.set(34)#set arrow in number
myslider.pack()

Button(root,text="get dollar",pady=6,padx=19,command=rate,bg="powder blue").pack()
root.mainloop()