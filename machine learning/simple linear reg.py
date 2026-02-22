import numpy as np # supervised learning
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
df=pd.read_csv("D:\gui\machine learning\house.csv")# read csv file
# print(df)
# %matplotlib inline
plt.xlabel('AREA')
plt.ylabel('price(US$)')
plt.scatter(df.area,df.price,color='aqua',marker='*')
# plt.show()
reg=linear_model.LinearRegression()
reg.fit(df[['area']],df.price)
print("area = 9900  and the price of this area is")
print(reg.predict([[5000]]))#[[]] are used because it is 2d array
print(reg.coef_)#y=mx+b(m is coef. and b is intercept)
print(reg.intercept_)
print(135.78767123*3300+180616.43835616432)
print(reg)