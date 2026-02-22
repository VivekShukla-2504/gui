from tkinter import*
import tkinter. messagebox as tmsg
import math
root=Tk()

root.geometry("736x864")


root.title("🕉🕉vivek ka calculator ")
root.configure(background="lightgoldenrod1")
l=Label(root,text="🕉🕉🕉🕉🕉CALCULATOR",bg="powder blue",fg="black",font="timesnewroman 30 bold")#overstrike,roman,normal
l.pack(side=TOP)
def click(event):
    global scvalue
    txt = event.widget.cget("text")
    
    if txt=="=":
        if scvalue.get().isdigit():
            value=int(scvalue.get())
        else:
            try:
              value=eval(screen.get())
            except Exception as e:
                print(e)
                value="Expression Error"
                tmsg.showinfo("error","expression error ")
        scvalue.set(value)
        screen.update()
    elif txt=="c":
        scvalue.set("")
        screen.update()
    elif txt=="pi":
        value=math.pi
        scvalue.set(value)
        screen.update()
                
    elif txt=="sqrt":
        
        value=math.sqrt(float(scvalue.get()))
        scvalue.set(value)
        screen.update()
    elif txt=="log":
        value=math.log10(float(scvalue.get()))
        scvalue.set(value)
        screen.update()
    elif txt=="!":
        value=math.factorial(int(scvalue.get()))
        scvalue.set(value)
        screen.update()
    elif txt=="sin":
        value=math.sin(math.radians(float(scvalue.get())))
        scvalue.set(value)
        screen.update()
    elif txt=="cos":
        value=math.cos(math.radians(float(scvalue.get())))
        scvalue.set(value)
        screen.update()
    elif txt=="tan":
        value=math.tan(math.radians(float(scvalue.get())))
        scvalue.set(value)
        screen.update()
    elif txt=="e":
        #value=math.e#((scvalue.get()))
        scvalue.set("2.718281828459045")
        screen.update()
    else:           
        scvalue.set(scvalue.get()+txt)
        screen.update()

root.iconbitmap("9.png")
scvalue=StringVar()
scvalue.set("")
screen=Entry(root,textvar=scvalue,font="lucida 40 italic")
screen.pack()
f=Frame(root,bg="black")
f.pack()
b=Button(f,text="9",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=24)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="8",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=14)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="7",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=14)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="+",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=14)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="(",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=16)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text=")",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=16)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)


#
f=Frame(root,bg="black")
f.pack()
b=Button(f,text="6",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=15)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="5",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=15)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="4",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=15)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="-",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=15)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="e",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=12)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="sin",font="lucida 24 bold",bg="powder blue",borderwidth=4,pady=10,padx=14)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
#
f=Frame(root,bg="black")
f.pack()
b=Button(f,text="3",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=14)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="2",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=13)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="1",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=13)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="*",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=13)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="pi",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=13.5)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="cos",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=9)
b.pack(side=LEFT,padx=10,pady=19)
b.bind("<Button>",click)
#
f=Frame(root,bg="black")
f.pack()
b=Button(f,text="00",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=10)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="0",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=13)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="c",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=12)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="=",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=12)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="sqrt",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=3)
b.pack(side=LEFT,padx=7,pady=9)
b.bind("<Button>",click)
b=Button(f,text="tan",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=6)
b.pack(side=LEFT,padx=7,pady=9)
b.bind("<Button>",click)

##
f=Frame(root,bg="black")
f.pack()
b=Button(f,text="//",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=17)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="/",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=14)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="%",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=10)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text=".",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=12)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="!",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=10)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)
b=Button(f,text="log",font="lucida 25 bold",bg="powder blue",borderwidth=4,pady=10,padx=12)
b.pack(side=LEFT,padx=10,pady=14)
b.bind("<Button>",click)

root.mainloop()