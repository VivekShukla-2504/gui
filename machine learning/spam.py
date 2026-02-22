import numpy as np
import pandas as pd
from nltk.corpus import stopwords
import string
df= pd.read_csv("D:\gui\machine learning\spam.csv")
# print(df.shape)
# print(df.sample(5))
# sabse pehle ham 1.data cleaning karenge
# 2.EncodingWarning            4.model building
# 3.text preprocessing         5.evaluation
# 6.improvements               7 website                  8. deploy
# step 1. data cleaning
# print(df.info())
df.drop(columns=['Unnamed: 2','Unnamed: 3','Unnamed: 4'],inplace=True)
# print(df.sample(5))
df.rename(columns={'v1':'target','v2':'text'},inplace=True)
# print(df.sample(5))
# ab ham ham aur spam ko numbering karenge
from sklearn.preprocessing import LabelEncoder
encoder=LabelEncoder()
df['target']=encoder.fit_transform(df['target'])
# print(df.head(10))
# check for  duplicate value
# print(df.duplicated().sum())
#remove duplicates
df=df.drop_duplicates(keep='first')
# print(df.duplicated().sum())
# second step explotery data analytics(eda)
# print(df.head())
# print(df['target'].value_counts())
# so data is imbalance
# ab ham pta karenge ki kitne words sentence etc hai
# uske liye nltk  library use karennge
import nltk 
#nltk.download('punkt')
#nltk.download('stopwords')
df['num_characters'] = df['text'].apply(len)
# print(df.head())
# fetch number of words
df['num_words']=df['text'].apply(lambda x:len(nltk.word_tokenize(x)))
df['num_sentences']=df['text'].apply(lambda x:len(nltk.sent_tokenize(x)))
# print(df.head())
# step 3 data preprocessing
# . lower case                       . tokenization          . removing special characters
# removing stop words and punctuation     . stemming
# in sabko karne ke liye ham ek func banayenge
from nltk.stem.porter import PorterStemmer
ps=PorterStemmer()
ps.stem('loving')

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
import matplotlib.pyplot as plt
transform('Go until jurong point,Cine there got amore ')
df['transformed_text']=df['text'].apply(transform)
# print(df.head(10))
# ab hame  world cloud use karna padega taki jo important words ho unhe big karke dikhaye ye anaconda me install hota hai
# import WordCloud
# wc=WordCloud(width=50,height=50,min_font_size=10,background_color='white')
# spam_wc=wc.generate(df[df['target']==1]['transformed_text'].str.cat(sep=""))
# plt.imshow(spam_wc)
# plt.show()
# step 4 model building
# to solve these problem we can use naive base algorithm first
# target to numerical hai per text to numerical nahin hai isliye sabse pehle text ko vector me badlenge
# from sklearn.feature_extraction.text import CountVectorizer
# cv = CountVectorizer()
# x=cv.fit_transform(df['transformed_text']).toarray()
# print(x.shape)
# # ab hame y me bhi extract karna hai
# y=df['target'].values
# print(y)
# from sklearn.model_selection import train_test_split
# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=2)
# from sklearn.naive_bayes import GaussianNB,MultinomialNB,BernoulliNB
# from sklearn.metrics import  accuracy_score,confusion_matrix,precision_score
# gnb=GaussianNB()
# mnb=MultinomialNB()
# bnb=BernoulliNB()
# gnb.fit(x_train,y_train)
# y_pred1=gnb.predict(x_test)
# print(accuracy_score(y_test,y_pred1))
# print(confusion_matrix(y_test,y_pred1))
# print(precision_score(y_test,y_pred1))
# # gnb bahut kharab score kar raha hai isliye mnb ka use karenge
# mnb.fit(x_train,y_train)
# y_pred2=mnb.predict(x_test)
# print(accuracy_score(y_test,y_pred2))
# print(confusion_matrix(y_test,y_pred2))
# print(precision_score(y_test,y_pred2))
# # hame precision_score high chahiye isliye ab BernoulliNB ka use karenge
# bnb.fit(x_train,y_train)
# y_pred3=bnb.predict(x_test)
# print(accuracy_score(y_test,y_pred3))
# print(confusion_matrix(y_test,y_pred3))
# print(precision_score(y_test,y_pred3))
# achcha pre_score paane ke liye tfidfvectorizer ka use karunga
from sklearn.feature_extraction.text import CountVectorizer,TfidfVectorizer
tfidf=TfidfVectorizer(max_features=3000)
x=tfidf.fit_transform(df['transformed_text']).toarray()
# print(x.shape)
# ab hame y me bhi extract karna hai
y=df['target'].values
# print(y)
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=2)
from sklearn.naive_bayes import GaussianNB,MultinomialNB,BernoulliNB
from sklearn.metrics import  accuracy_score,confusion_matrix,precision_score
gnb=GaussianNB()
mnb=MultinomialNB()
bnb=BernoulliNB()
# gnb.fit(x_train,y_train)
# y_pred1=gnb.predict(x_test)
# print(accuracy_score(y_test,y_pred1))
# print(confusion_matrix(y_test,y_pred1))
# print(precision_score(y_test,y_pred1))
# gnb bahut kharab score kar raha hai isliye mnb ka use karenge
mnb.fit(x_train,y_train)
y_pred2=mnb.predict(x_test)
print(accuracy_score(y_test,y_pred2))
print(confusion_matrix(y_test,y_pred2))
print(precision_score(y_test,y_pred2))
# hame precision_score high chahiye isliye ab BernoulliNB ka use karenge
# bnb.fit(x_train,y_train)
# y_pred3=bnb.predict(x_test)
# print(accuracy_score(y_test,y_pred3))
# print(confusion_matrix(y_test,y_pred3))
# print(precision_score(y_test,y_pred3))
# mnb jyada score kar raha hai kyunki data imbalance ha to mnb use karenge
# tfidf---> mnb 
# to ab ham compare karenge side by side sabhi model ko use karke ki koi mnb se better hai
# bahut mathapachchi karne ke baad ye pta chala ki mnb sabse best hai to ham wahi use karenge
# from xgboost import XGBClassifier
# ab ham pipeline banyenge jo ham apne webssite me use karenge
import pickle
pickle.dump(tfidf,open('vecotrizer.pkl','wb'))
pickle.dump(mnb,open('model.pkl','wb'))