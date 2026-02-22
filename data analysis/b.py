We can merge both file into one files 

movies=movies.merge(credits,on='title') 

 

After merging both files there are 23 columns in my dataset  

 

 

 

 

 

#data preprocessing  

 

we have multiple columns. Now I drop all unnecessary columns from my dataset which is not necessary to recommend a movie.  

movies=movies[['movie_id','title','overview','genres','keywords','cast','crew']]  

These are few necessary columns in our datasets  

 

  

 

#check null values in dataset 

print(movies.isnull().sum()) 

 

#there are 3 null values  so i will drop them 

 

movies.dropna(inplace=True) 

#now we can preprocess our remaining columns 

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

df['tags']=df['tags'].apply(lambda x:" ".join(x)) 

 