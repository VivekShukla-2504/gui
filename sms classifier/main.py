import pickle 
import string 
from nltk.corpus import stopwords
import nltk
from tkinter import *
root=Tk()

from nltk.stem.porter import PorterStemmer
ps=PorterStemmer()
def transform(text):
    text=text.lower() # . lower case      
    text=nltk.word_tokenize(text)#tokenization 
    y=[]
    for i in text:
        if i.isalnum():
            y.append(i) #removing special characters
    text=y[:]
    y.clear()
    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:#removing stop words and punctuation
            y.append(i)
    text=y[:]
    y.clear()
    for i in text:
        y.append(ps.stem(i))
    return" ".join(y)
tfidf=pickle.load(open('vecotrizer.pkl','rb'))
model=pickle.load(open('model.pkl','rb'))
root.title("vivek shukla")
Label(root,text="EMAIL/SMS SPAM DETECTION SYSTEM",bg="white").pack()
text_Input=StringVar()
text_Input.set(Text)
root.mainloop()
