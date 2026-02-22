import numpy as np #
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
import math
#MEAN Squared Error mse=1/n*E(Yi-(MXi+B))ka square(2)
# gradient descent is an algo that finds best fit line for given training data set
# create gradient function
def gradient_descent(x,y):
    m_cur=b_cur=0
    iteration=9000
    n=len(x)
    learning_rate=0.08
    for i in range(iteration):
        # y= mx+b
        y_predicted=m_cur*x+b_cur
        costfunction=1/n*sum([val**2 for val in (y-y_predicted)])
        #D/Dm=2/n E-Xi(Yi-(MXi+B))  
        md=-(2/n)*sum(x*(y-y_predicted)) 
        #D/Db=2/n E-(Yi-(MXi+B)) 
        bd=-(2/n)*sum(y-y_predicted)  
        #m=m-learning rate*D/Dm
        m_cur=m_cur-learning_rate*md
        #b=b-learning rate*D/Db
        b_cur=b_cur-learning_rate*bd
        print("m {},b {},costfunction {},iteration {}".format(m_cur,b_cur,costfunction,i))
x=np.array([1,2,3,4,5])
y=np.array([5,7,9,11,13])
gradient_descent(x,y)