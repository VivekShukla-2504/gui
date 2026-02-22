import numpy as np #
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
pio.templates
import seaborn as sns
import matplotlib.pyplot as plt
# %matplotlib inline
from sklearn.datasets import fetch_california_housing
fetch_california_housing=fetch_california_housing()
x=fetch_california_housing.data
y=fetch_california_housing.target
data=pd.DataFrame(x,columns=fetch_california_housing.feature_names)
data["SalePrice"]=y
print(data.head())
print(fetch_california_housing.DESCR)# see the info about the dataset
print(data.shape)# see rows and columns
print(data.info)
print(data.describe())# describe data like -- mean of data,max,min,
print(data.isnull().sum)
sns.pairplot(data,height=2.5)
plt.tight_layout()
sns.displot(data["SalePrice"])