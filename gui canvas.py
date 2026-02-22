# convas widget= use for make line ,rectangle in gui
from tkinter import *
#from turtle import down
#from venv import create
root=Tk()
root.title("welcome to my GUI")
canvas_width=1080
canvas_height=1080
root.geometry(f"{canvas_height}x{canvas_width}")
can_s=Canvas(root,width=canvas_width,height=canvas_height)
can_s.pack()
# the line goes from(x1,y1)to(x2,y2) cordinate geometry
can_s.create_line(800,500,100,900,fill="red")# for draw a line
can_s.create_rectangle(3,2,800,400,fill="white")
can_s.create_text(800,400,text="vivek shukla",font="arial 56 bold",fill="black")
can_s.create_arc(800,400,600,300,fill="blue")
can_s.create_oval(3,2,800,400,fill="black")
can_s.create_polygon(200,300,500,600,700,900,fill="powder blue")


root.mainloop()
