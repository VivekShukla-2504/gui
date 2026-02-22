#k fold cros validation -- evaluate the  model performance and  give avg of the score
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
digits=load_digits()
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(digits.data,digits.target,test_size=0.3)
lr=LogisticRegression()
lr.fit(x_train,y_train)
print(lr.score(x_test,y_test))
# same problem solve by svm 
svm=SVC()
svm.fit(x_train,y_train)
print(svm.score(x_test,y_test))
# same problem solve by random forest classifier
rf=RandomForestClassifier()
rf.fit(x_train,y_train)
print(rf.score(x_test,y_test))
# print(x_train)
# ab ise 10 bar run karunga phir uske score ka avg nikalunga wahi uska best score 
from sklearn.model_selection import KFold
kf=KFold(n_splits=3)# nsplit  no of split
print(kf)
for train_index,test_index in kf.split([1,2,3,4,5,6,7,8,9]):
    print(train_index,test_index)
#chahe alag alag print karwao chahe aise function banake score nikalo kisi bhi upar use hue model ko
def get_score(model,x_train,x_test,y_train,y_test):
    model.fit(x_train,y_train)
    # return model.score(x_test,y_test)
get_score(LogisticRegression(),x_train,x_test,y_train,y_test)
from sklearn.model_selection import StratifiedGroupKFold
fold=StratifiedGroupKFold(n_splits=3)
# score_logistic=[]
# score_svm=[]
# score_rf=[]
# for train_index,test_index in fold.split(digits.data,digits.target):
#     x_train,x_test,y_train,y_test=digits.data[train_index],digits.data[test_index],digits.target[train_index],digits.target[test_index]
#     score_logistic.append(get_score(LogisticRegression(),x_train,x_test,y_train,y_test))
#     score_svm.append(get_score(SVC(),x_train,x_test,y_train,y_test))
#     score_rf.append(get_score(RandomForestClassifier(),x_train,x_test,y_train,y_test))
# print(score_svm)