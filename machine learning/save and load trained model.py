# save and load trained model using,  supervised learning
# 1 pickle
# 2 sklearn joblib
from pyexpat import model
import numpy as np #
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
# from sklearn.externals import Joblib
import pickle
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
print(reg.predict([[5000]]))
print(reg.coef_)#y=mx+b(m is coef. and b is intercept)
print(reg.intercept_)
print(135.78767123*3300+180616.43835616432)
print(reg)
# joblib.dump(model,'model_joblib')
# mj=joblib.load('model_joblb')
# with open('model_pickle','wb') as file:
#     pickle.dump(model,file)
# with open('model_pickle','rb')as f:
#     np=pickle.load(f)
#     print(np.coef_)
