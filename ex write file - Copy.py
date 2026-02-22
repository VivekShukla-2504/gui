from tkinter import*
import tkinter .messagebox as tmsg
root=Tk()
root.geometry("456x789")
def rates():
    r=rate.get()
    with open("hello.txt","w") as h:
        h.write(str(r))
        tmsg.showinfo("amount credited!",f"we have credited  {rate.get()}  dollars in to your bank account")
   
    print(f"we have credited  {rate.get()}  dollars  in to your bank account")
Label(root, text="how was the food?").pack()
rate=Scale(root,from_=0,to=10,orient="horizontal")
rate.pack()

Button(text="Rate us",command=rates).pack()
root.mainloop()