# random forest algo majority of vote ko  hi randomly select karta hai -->supervised learning
# use  karenge hand written digits ko 
import pandas as pd
from sklearn.datasets import load_digits
dig=load_digits()
# print(dig.data[0])
import matplotlib.pyplot as plt
# plt.gray()
# plt.matshow(dig.images[0])
# plt.show()
df=pd.DataFrame(dig.data)
df['target']=dig.target
# print(df.head())
x=df.drop('target',axis='columns')
# print(x)
y=df.target
# print(y)
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
# print(len(x_train))
# print(len(x_test))
# print(len(x))
from sklearn.ensemble import RandomForestClassifier
model=RandomForestClassifier(n_estimators=200)
model.fit(x_train,y_train)
# print(model.score(x_test,y_test))
y_predicted=model.predict(x_test)
# print(y_predicted)
# print(y_test)
from sklearn.metrics import confusion_matrix
cm=confusion_matrix(y_test,y_predicted)
# print(cm)
# import matplotlib.pyplot as plt
import seaborn as sn
plt.figure(figsize=(10,7))
sn.heatmap(df,annot=True)
plt.xlabel('predicted')
plt.ylabel('Truth')
# plt.show()