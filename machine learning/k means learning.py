# unsupervised learning
from sklearn.cluster import KMeans
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from matplotlib import pyplot as plt
df=pd.read_csv('D:\gui\machine learning\k_means.csv')
print(df.head())
plt.scatter(df.AGE,df['INCOME($)'])
plt.xlabel('AGE')
plt.ylabel('INCOME($)')
# plt.show()
# km=KMeans(n_clusters=3)
# y_predicted=km.fit_predict(df[['AGE','INCOME($)']])
# print(y_predicted)
# df['cluster']=y_predicted
print(df.head())
# print(km.cluster_centers_)
# df1=df[df.cluster==0]
# df2=df[df.cluster==1]
# df3=df[df.cluster==2]
# plt.scatter(df1.AGE,df1['INCOME($)'],color='aqua')
# plt.scatter(df2.AGE,df2['INCOME($)'],color='blue')
# plt.scatter(df3.AGE,df3['INCOME($)'],color='green')
# plt.xlabel('AGE')
# plt.ylabel('INCOME($)')
# plt.legend()
plt.show()
#scalling bigadi hai isliye cluster sahi se nahin ho raha hai
# to ab scalling sahi karenge
scaler=MinMaxScaler()
scaler.fit(df[['INCOME($)']])
df['INCOME($)']=scaler.transform(df[['INCOME($)']])

scaler.fit(df[['AGE']])
df['AGE']=scaler.transform(df[['AGE']])
print(df.head())
km=KMeans(n_clusters=3)
y_predicted=km.fit_predict(df[['AGE','INCOME($)']])
print(y_predicted)
df['cluster']=y_predicted
df1=df[df.cluster==0]
df2=df[df.cluster==1]
df3=df[df.cluster==2]
plt.scatter(df1.AGE,df1['INCOME($)'],color='aqua')
plt.scatter(df2.AGE,df2['INCOME($)'],color='black')
plt.scatter(df3.AGE,df3['INCOME($)'],color='green')
# plt.xlabel('AGE')
# plt.ylabel('INCOME($)')
# plt.legend()
#centroids ko bhi plot kar sakte ho
plt.scatter(km.cluster_centers_[:,0],km.cluster_centers_[:,1],color='red',marker='+',label='centroid')
# plt.show()
# ab elbow method use karo taki pta chale ki kitna k ki value hogi yahan to 3 hai hai
# sse calculate karenge
sse=[]
k_rng=range(1,10)
for k in k_rng:
    km=KMeans(n_clusters=k)
    km.fit(df[['AGE','INCOME($)']])
    sse.append(km.inertia_)
print(sse)
plt.xlabel('k')
plt.ylabel('sum of squared error')
plt.plot(k_rng,sse)
plt.show()