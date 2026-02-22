# Logistic reg= this is used in catagorical data i.e classification -- supervised learning
#  example of classification-- which party a person is going to vote for?
# 1. BJP 2.CONGRESS 3. AAP  <--- this is a multiclass classification
# there are two types of log reg----
# 1 binary class....
# 2. multiclass clas...
#  first we know that what is binary classification   yes /no ya 1/0
import numpy as np #
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
df=pd.read_csv("D:\gui\machine learning\house.csv")
# print(df)
# plt.scatter(df.age,df.have_insurance,marker ='+',color='red')
# plt.show()
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(df[['age']],df.have_insurance,test_size=0.1)
# print(len(x_train))
# print(len(x_test))
# print(x_train)
# print(x_test)
#  create a logistic reg model
from sklearn.linear_model import LogisticRegression
model=LogisticRegression()
# print(x_test)
model.fit(x_train,y_train)
print(model.predict(x_test))
# print(model.predict([[60]]))
print(model.predict_proba(x_test))