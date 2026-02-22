import numpy as np
import pandas as pd
import sklearn 
import ast
import nltk
movies=pd.read_csv('D:\gui\data analysis\movies.csv')
credits=pd.read_csv('D:\gui\data analysis\credits.csv')
#print(movies.head(1))
#print(credits.head(1)['cast'])
# ab dono datasets ko merge karna padega
movies=movies.merge(credits,on='title')
#print(movies.head(1))
#budget high hone per ye jaruri nahin hai ki ham use pasand kare to isko hata denge ham,original ko ham nahin rakhenge kunki 95% english hai
#hame jarurat hai geners, id,keywords,title, overview,cast,crew
movies=movies[['movie_id','title','overview','genres','keywords','cast','crew']]

#ab hame  3 columns banane hai movie-id,title,tags
#jiske liye baki columns ko merge karenge
#iske liye preprocessing karna padega
print(movies.isnull().sum())
#overview me 3 null hai to drop kardo
movies.dropna(inplace=True)

#check duplicate row
#generes ko preprocess karunga
def convert(obj):
    l=[]
    for i in ast.literal_eval(obj):
        l.append(i['name'])
    return l
movies['genres']=movies['genres'].apply(convert)
movies['keywords']=movies['keywords'].apply(convert)

def convert3(obj):
    l=[]
    counter=0
    for i in ast.literal_eval(obj):
        if counter != 3:
            l.append(i['name'])
            counter+=1
        else:
            break
    return l

movies['cast']=movies['cast'].apply(convert3)

def convertd(obj):
    l=[]
    counter=0
    for i in ast.literal_eval(obj):
        if i['job'] == 'Director':
            l.append(i['name'])
            break
    return l
movies['crew']=movies['crew'].apply(convertd)
#print(movies['crew'])
movies['overview']=movies['overview'].apply(lambda x:x.split())
#print(movies['overview'])
movies['genres']=movies['genres'].apply(lambda x:[i.replace(" ","")for i in x])
movies['keywords']=movies['keywords'].apply(lambda x:[i.replace(" ","")for i in x])
movies['cast']=movies['cast'].apply(lambda x:[i.replace(" ","")for i in x])
movies['crew']=movies['crew'].apply(lambda x:[i.replace(" ","")for i in x])
#print(movies)
movies['tags']=movies['overview']+movies['genres']+movies['keywords']+movies['cast']+movies['crew']
#print(movies)
df=movies[['movie_id','title','tags']]
#print(df)
df['tags']=df['tags'].apply(lambda x:" ".join(x))
#print(df)
#print(df['tags'][0])
#convert it in lower case
df['tags']=df['tags'].apply(lambda x:x.lower())
#print(df)
from nltk.stem.porter import PorterStemmer
ps = PorterStemmer()
def stem(text):
    y = []
    for i in text.split():
        y.append(ps.stem(i))
    return " ".join(y)
df['tags']=df['tags'].apply(stem)
#print(df['tags'])
#vectorization-=-=-=
from sklearn.feature_extraction.text import CountVectorizer
cv = CountVectorizer(max_features=5000,stop_words='english')
vectors = cv.fit_transform(df['tags']).toarray()
#print(vectors[0])
#ab ham cosine distance nikalenge eucladian distance ki jagah
#isliye sklearn se cosine libarary use kaarenge
from sklearn.metrics.pairwise import cosine_similarity
similarity=cosine_similarity(vectors)
#print(similarity[0])
def recommend(movie):
    movie_index = df[df['title']==movie].index[0]
    distance = similarity[movie_index]
    movies_list = sorted(list(enumerate(distance)),reverse=True,key=lambda x:x[1])[1:6]
    for i in movies_list:
        print(df.iloc[i[0]].title)


print(recommend('Avatar'))
import pickle
pickle.dump(df.to_dict(),open('movie_dnry.pkl','wb'))
pickle.dump(similarity,open('similarity.pkl','wb'))