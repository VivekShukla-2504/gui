import streamlit as st
import pickle 
import string 
from nltk.corpus import stopwords
import nltk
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
st.title("Email/sms spam classifier")
input_sms=st.text_input("enter the message")
# 1.preprocess 
if st.button('predict'):
  transfor_sms=transform(input_sms)
# 2. vectorize
  vector_input=tfidf.transform([transfor_sms])
# 3.predict
  result=model.predict(vector_input)[8]
# 4.display
  if result==1:
     st.header("spam")
  else:
     st.header("not spam")