from tkinter import *
import tkinter .messagebox as tmsg
root=Tk()

root.geometry("484x444")
root.title("slider tutorial")
def getdollar():
    r=myslider.get()
    with open("2.txt","w") as h:
      h.write(str(r))
      print(f"dear u give me  {myslider.get()}  rating for my food")
      tmsg.showinfo("dear customer thank you for  your feedback",f"dear customer u give me {myslider.get()} Rating")                
      if r>=7:
        tmsg.showinfo("feedback",f"thank you very much  sir for give me {myslider.get() } Rating ")    
      elif r>=4:
        tmsg.showinfo("feedback","thank you ")
      else:
        tmsg.showinfo("feedback","sorry! dear for poor food")

Label(root,text="would u like to rate us from 1 to 10",bg="white").pack()
myslider=Scale(root,from_=0,to=10,orient="horizontal",tickinterval=2)
#myslider.set(34)#set arrow in number
myslider.pack()

Button(root,text="rate us",pady=6,padx=19,command=getdollar,bg="powder blue").pack()
root.mainloop()