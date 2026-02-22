import numpy as np # supervised learning
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
import math

df=pd.read_excel("D:\gui\machine learning\multi2.xlsx")
# print(df)
# first fill all data i.e datapreprocessing find median of bedrrooms
med=df.bedrooms.median()
# print(med)
med_laghbagh=math.floor(med)
# print(med_laghbagh)
df.bedrooms=df.bedrooms.fillna(med_laghbagh)
# print(g)
#print(df)
# datapreprocessing over
reg=linear_model.LinearRegression()#create a linear reg object
reg.fit(df[['area','bedrooms','age']],df.price)
print("coeffic",reg.coef_)
print(" intercept",reg.intercept_)
print("predict price",reg.predict([[0,0,0]]))