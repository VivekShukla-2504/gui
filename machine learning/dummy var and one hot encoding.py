import numpy as np #
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
df=pd.read_excel("D:\gui\machine learning\dummyvar.xlsx")
# print(df)
dumies=pd.get_dummies(df.town)
# print(dumies)#dummies dataframe
# ab hamko dummies dataframe aur original df ko jodna hai
df_dummies=pd.concat([df,dumies],axis='columns')
# print(df_dummies)
# jab ek column se dusre ko drive karte hai to correlation ban jata hai hai to dono me se ek ek column ko hatana padta hai taki data learning me dikkat na ho
# to ab ham pehle dataframe se town wale tatha dusre datf se windsor wale column ko hatayenge 
# iske liye drop method use kareng
df_dummies.drop(['town','west windsor'],axis='columns',inplace=True)
# print(df_dummies)
# ab ham ek naya var banake price ko drop kar denge kyunki wo target var hai jo hame predict karna hai
x=df_dummies.drop('price',axis='columns')
print(x)
y=df_dummies.price
print(y)
# ab ham model create karenge
from sklearn.linear_model import LinearRegression
model=LinearRegression()
model.fit(x,y)# fit method model ko train karta hai
# ab hame predict karna hai ki
# 1. with 3400 sqr ft area in west windsor 
# 2. 2800 sqr ft home in robbinsville
print(model.predict([[3400,0,0]]))
print(model.predict([[2800,0,1]]))
print(model.score(x,y))
# print(model)
# ab ham ONE HOT ENCODING ka use  karenge same yahi cheej karne ke liye
from sklearn.preprocessing import LabelEncoder
le=LabelEncoder()
dfle=df
dfle.town=le.fit_transform(dfle.town)
# print(dfle)
x=dfle[['town','area']].values
# print(x)
y=dfle.price.values
# print(y)
from sklearn.preprocessing import OneHotEncoder
# Ohe=OneHotEncoder(categories=[0])
# Ohe.fit_transform(x).toarray()
# print(x)
from sklearn.compose import ColumnTransformer
ct=ColumnTransformer([("town",OneHotEncoder(),[0])],remainder='passthrough')
x=ct.fit_transform(x)
x=x[:,1:]
print(x)
model.fit(x,y)
# monroe wali drop kara hai pehla robbinsivlle ki hai dusri windsor ki hai column
print(model.predict([[0,1,3400]]))
print(model.predict([[1,0,2800]]))