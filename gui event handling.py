from logging import root
from tkinter import*
root=Tk()
def vivek(event):
        print(f"you are my good son  {event.x},{event.y}\n")
root.geometry("700x500")
root.title("vivek ji")
l=Button(root,text="click me please",bg="powder blue",borderwidth=5,pady=15)

l.pack()
#evnt handling ==== program
l.bind('<Button-1>',vivek)
#l.bind('<Double-1>',quit) when we use not responding why???????
root.mainloop()