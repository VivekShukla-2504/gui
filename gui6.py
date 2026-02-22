#exercise 1 akhbar TODO:incomplete program
from tkinter import*
from PIL import ImageTk,Image
def every_100(text):
   final_text=""
   for i in range(0,len(text)):
     final_text +=text[i]
     if i%100==0 and i!=0:

        final_text+="\n"
   return final_text
root=Tk()
root.title("vivek news-Rohit tak")
root.geometry=("1200x1200")
texts=[]
photos=[]
for i in range(0,3):
    with open(f"{i+1}.txt")as f:
        text=f.read()
        texts.append(every_100(text))
    image=Image.open(f"{i+1}.png")
    #Resize these images
    image=image.resize((585,235),Image.ANTIALIAS)
    photos.append(ImageTk.PhotoImage(image))

f0=Frame(root,width=1000,height=1200)
Label(f0,text="vivek ke hitman ki news",font="arrival 33 bold").pack()
f0.pack()     
Label(f0,text="august 20,2022",font="lucida 13 bold").pack()

f1=Frame(root,width=1000,height=400)
Label(f1,text=texts[0],pady=22,padx=22).pack(side="left")
Label(f1,image=photos[0],anchor="e").pack()
f1.pack(anchor="w")

f2=Frame(root,width=900,height=200,pady=14)
Label(f2,text=texts[1],pady=22,padx=22).pack(side="right")
Label(f2,image=photos[1],anchor="e").pack(padx=22)
f2.pack(anchor="w")

f3=Frame(root,width=900,height=200,pady=14,padx=24)
Label(f3,text=texts[2],pady=22,padx=22).pack(side="left")
Label(f3,image=photos[2],anchor="e").pack()
f3.pack(anchor="w")
root.mainloop()