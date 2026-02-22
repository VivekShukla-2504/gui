 #support vec. machine draws a hyper  plane in n dimensional space -->supervised learning
# such that it maximizes margin between classification groups
# two parameters gama and regularization
# gama  jab far away point ko bhi include karo to  wah low gamma 
# tatha jab near way point ko include karo to use high gamma bolte hai
# jab error of margin bahut kam ho jaye is tarah se overfit karo line ko tab use high regularization kahte nai
# tatha jab kuch error of margin ko tollerate kardo matlb andekha karke ek smooth line draw kardo  to use low regularization kahte hai 
import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
from sklearn.datasets import load_iris
dig=load_iris()
# print(dir(dig))
print(dig.feature_names)
# print(dig.target_names)
# ab ham dataframe banate hai isse visualization achcha hota hai
df=pd.DataFrame(dig.data,columns=dig.feature_names)
# print(df.head())
df['target']=dig.target
# print(df)
# dataframe ko easy karne ke liye flower ka name 
# append karna padega taki esy ho jaye ki 0 pe kon sa flower hai 1 pe kon sa hai etc
df['flower_names']=df.target.apply(lambda x:dig.target_names[x])
# print(df.head())
df0=df[:50]
df1=df[50:100]
df2=df[100:]
import matplotlib.pyplot as plt
#ab visualize karenge data ko
plt.xlabel('sepal length')
plt.ylabel('sepal width')
plt.scatter(df0['sepal length (cm)'],df0['sepal width (cm)'],color="green",marker='+')
plt.scatter(df1['sepal length (cm)'],df1['sepal width (cm)'],color="blue",marker='+')
# plt.show()
plt.xlabel('petal length')
plt.ylabel('petal width')
plt.scatter(df0['petal length (cm)'],df0['petal width (cm)'],color="green",marker='+')
plt.scatter(df1['petal length (cm)'],df1['petal width (cm)'],color="blue",marker='+')
# plt.show()
#data is simple so dont use karnel  only use svm
# test and split karenge data ko
from sklearn.model_selection import train_test_split
x=df.drop(['target','flower_names'],axis="columns")
y=df.target
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
#ab ham svm model banayenge
from sklearn.svm import SVC
model=SVC()
model.fit(x_train,y_train)
# print(model.score(x_test,y_test))
# print(x_test)
# print(y_test)
print(model.predict([[ 6.5,2.8,4.6,1.5]]))
# model_vivek=SVC(C=10)
# model_vivek.fit(x_train,y_train)
# print(model_vivek.score(x_test,y_test))
# a gamma ko check karenge

# model_vivek=SVC(gamma=10)
# model_vivek.fit(x_train,y_train)
# print(model_vivek.score(x_test,y_test))
# ab ham karnel ko check karenge
model_kernel=SVC(kernel='linear')
model_kernel.fit(x_train,y_train)
print(model_kernel.score(x_test,y_test))