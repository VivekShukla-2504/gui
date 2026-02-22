import pandas as pd
import numpy as np
import math
df=pd.read_csv("D:\gui\machine learning\diabetes.csv")
print(df.head())
print(df.isnull().sum())
print(df.describe())
print(df.Outcome.value_counts())
x=df.drop("Outcome",axis='columns')
y=df.Outcome
from sklearn.preprocessing import StandardScaler
scaler=StandardScaler()
x_scaled=scaler.fit_transform(x)
print(x_scaled[:3])
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x_scaled,y,stratify=y,random_state=10)
print(x_train.shape)
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score
scores=cross_val_score(DecisionTreeClassifier(),x,y,cv=5)
print(scores)
print(scores.mean())
from sklearn.ensemble import BaggingClassifier
bag_model= BaggingClassifier(
    base_estimator=DecisionTreeClassifier(),
    n_estimators=100,
    max_samples=0.8,
    oob_score=True,
    random_state=0
)
bag_model.fit(x_train,y_train)
print(bag_model.oob_score_)
print(bag_model.score(x_test,y_test))
scores=cross_val_score(bag_model,x,y,cv=5)
print(scores)
print(scores.mean())