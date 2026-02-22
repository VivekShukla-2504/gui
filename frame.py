from tkinter import*
root=Tk()
root.geometry("567x648")
root.title("my gui with vivek")
# # attributes of level and pack
#title_label=Label(text=''' vivek shukla ji bahut acchche hai wo bahut badtamij hai ye namkeen khata hai''',bg="red",fg="green",padx=13,pady=98,font="comicsansms 9 bold",borderwidth=3,relief=SUNKEN)
#title_label.pack(side=LEFT,fill=Y,padx=34,pady=34,anchor="se")
#Frame
f1=Frame(root,bg="powder blue",borderwidth=6,relief=SUNKEN)
f1.pack(side=LEFT,fill="y")

f2=Frame(root,bg="powder blue",borderwidth=6,relief=FLAT)
f2.pack(side=TOP,fill="x")
l=Label(f1,text="vks tkinter-replit",fg="orange",font="comicsansms 12 bold")
l.pack(pady=142)
l=Label(f2,text="welcome vks tkinter-replit",font="helvetica 16 italic",fg="gold",pady=22,bg="silver")
l.pack()
root.mainloop()