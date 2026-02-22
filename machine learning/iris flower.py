import numpy as np #supervised learning
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
from sklearn.datasets import load_iris
dig=load_iris()
print(dir(dig))
from sklearn.linear_model import LogisticRegression
model=LogisticRegression()
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(dig.data,dig.target,test_size=0.2)
print(len(x_train))
print(len(x_test))
model.fit(x_train,y_train)
print(model.predict(x_test))
print(y_test)
print(model.score(x_train,y_train))
print(dig.target[:5])
y_predicted=model.predict(x_test)
from sklearn.metrics import confusion_matrix
df=confusion_matrix(y_test,y_predicted)
print(df)
import seaborn as sn
plt.figure(figsize=(10,7))
sn.heatmap(df,annot=True)
plt.xlabel('predicted')
plt.ylabel('Truth')
plt.show()