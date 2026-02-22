import numpy as np
from matplotlib import pyplot as plt
import matplotlib
import math
import pandas as pd
matplotlib.rcParams["figure.figsize"]=(20,10)
df=pd.read_csv("D:\gui\machine learning\Bengaluru_house_price.csv")
print(df.head())
print(df.groupby('area_type')['area_type'].agg('count'))
df1=df.drop(['area_type','availability','balcony','society'],axis='columns')
print(df1.head())
print(df1.isnull().sum())
# drop na columns jo khali hai column usko
df2=df1.dropna()
print(df2.isnull().sum())
print(df2.shape)
print(df2['size'].unique())
# ab 2 bhk,4 bedrooms ,3bhk,4 bhk etc print hua to ab ham naya column "bhk" banyenge jisme sirf iska aage wala number hoga
df2['bhk']=df2['size'].apply(lambda x:int(x.split(' ')[0]))
print(df2.head())
print(df2['bhk'].unique())
print(df2[df2.bhk>20])
# ab 4684 rows me ek galti hai total_sqt me ye bata raha hai ki 2400 sqt me 43 bedrooms hai jo baad me sahi karna padega
# ab hame total_sqft ko explore karna padega ki kuch galti to nahin hai
print(df2.total_sqft.unique()) 
# ab yahan pe range me aa raha hai is exact value karna padega dono ka avg leke
# to ab ham ek func banayenge iske liye
# df1['total_sqft']=df1['total_sqft'].apply(str)
def is_float(x):
    try:
       str(x)
    except:
        return False
    return True

print(df2[~df2['total_sqft'].apply(is_float)].head(10))
def convert_sqft_to_number(x):
    tokens=x.split('-')
    if len(tokens)==2:
        print((float(tokens[0])+float(tokens[1]))/2)
    try:
        return str(x)
    except:
        return None
convert_sqft_to_number('')
df3=df2.copy()
df3['total_sqft']=df3['total_sqft'].apply(convert_sqft_to_number)
print(df3.head(1))
# print(df3['total_sqft'])