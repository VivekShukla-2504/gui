#decision tree -- complex data ke liye use kiya jata hai classify----supervised learning
import numpy as np #
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model

df=pd.read_csv("D:\gui\machine learning\decision.csv")
# print(df)
x=df.drop('salarymorethan100k',axis='columns')
# print(x)
y=df['salarymorethan100k']
# print(y)
# ab ham label encoderclass use karenge
from sklearn.preprocessing import LabelEncoder
le_company=LabelEncoder()
le_job=LabelEncoder()
le_degree=LabelEncoder()
x['company_n']=le_company.fit_transform(x['company'])
x['job_n']=le_job.fit_transform(x['job'])
x['degree_n']=le_degree.fit_transform(x['degree']) #ye sab label number columns hai
print(x)
#ab hame company job aur degree ko drop karna hai
x.drop(['company','job','degree'],axis='columns',inplace=True)
print(x)
from sklearn import tree
model=tree.DecisionTreeClassifier()
model.fit(x,y)
# print(model.score(x,y))
# ab hame predict karna hai ki google me kam karte hue bachelors google engineer ki salary 100k hoga ki nahin
print(model.predict([[2,1,0]]))

print(model.score(x,y))