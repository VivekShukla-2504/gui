from tkinter import*
import random
from PIL  import ImageTk,Image
import time;
root=Tk()




#photo=PhotoImage(file="8.png")

#l=Label(image=photo)
#l.pack()


root.geometry("1600x800+0+0")
root.title("calculator-vivek shukla")
#root.iconbitmap("8.png")
root.configure(background="sky blue")
text_Input=StringVar()
operator=""
Tops=Frame(root,width=1600,height=50,bg="powder blue",relief=SUNKEN)
Tops.pack(side=TOP)
f1=Frame(root,width=800,height=700,bg="powder blue",relief=SUNKEN)
f1.pack(side=LEFT)
f2=Frame(root,width=300,height=700,bg="powder blue",relief=SUNKEN)
f2.pack(side=RIGHT)
#time
time.localtime=time.asctime(time.localtime(time.time()))
#============================================info==
lblInfo=Label(Tops,font=('arial', 50,' bold') ,text="calculator",fg="Steel blue",bd=10,anchor='w')
lblInfo.grid(row=0,column=0)
lblInfo=Label(Tops,font=('arial', 20,' bold') ,text=time.localtime,fg="Steel blue",bd=10,anchor='w')
lblInfo.grid(row=1,column=0)
# =====calculator==
def btnclick(numbers):
    global operator
    operator=operator+str(numbers)
    text_Input.set(operator)
def btnclearDisplay():
    global operator
    operator=""
    text_Input.set("")
def btnEqualsInput():
    global operator
    sumup=str(eval(operator))
    text_Input.set(sumup)
    operator=""
    

txtDisplay=Entry(f2,font="arial 20 bold",textvariable=text_Input,bd=10,insertwidth=4,bg="powder blue",justify='right')
txtDisplay.grid(columnspan=4)
btn7=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="7",bg="powder blue",command=lambda:btnclick(7)).grid(row=2,column=0)

btn8=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="8",bg="powder blue",command=lambda:btnclick(8)).grid(row=2,column=1)

btn9=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="9",bg="powder blue",command=lambda:btnclick(9)).grid(row=2,column=2)

Addition=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="+",bg="powder blue",command=lambda:btnclick("+")).grid(row=2,column=4)
#=========
btn4=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="4",bg="powder blue",command=lambda:btnclick(4)).grid(row=3,column=0)

btn5=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="5",bg="powder blue",command=lambda:btnclick(5)).grid(row=3,column=1)

btn6=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="6",bg="powder blue",command=lambda:btnclick(6)).grid(row=3,column=2)

Substraction=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="-",bg="powder blue",command=lambda:btnclick("-")).grid(row=3,column=4)

#================
btn1=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="1",bg="powder blue",command=lambda:btnclick(1)).grid(row=4,column=0)

btn2=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="2",bg="powder blue",command=lambda:btnclick(2)).grid(row=4,column=1)

btn3=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="3",bg="powder blue",command=lambda:btnclick(3)).grid(row=4,column=2)

multiplication=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="*",bg="powder blue",command=lambda:btnclick("*")).grid(row=4,column=4)
#===========================================================

btn0=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="0",bg="powder blue",command=lambda:btnclick(0)).grid(row=5,column=0)

btnclear=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="c",bg="powder blue",command=btnclearDisplay).grid(row=5,column=1)

btnequals=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="=",bg="powder blue",command=btnEqualsInput).grid(row=5,column=2)

Divission=Button(f2,padx=16,pady=16,bd=8,fg="black",font="arial 20 bold",text="/",bg="powder blue",command=lambda:btnclick("/")).grid(row=5,column=4)

Button(text="close",command=root.destroy).pack(side=BOTTOM)# detroy window
root.mainloop()