#!/usr/bin/env python
# coding: utf-8

# In[42]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from scipy.spatial.distance import cdist
from sklearn.preprocessing import MinMaxScaler
from sklearn import preprocessing


# In[7]:


data= pd.read_excel("Mall Customers.xlsx")


# In[8]:


data.head()


# In[9]:


data.tail()


# In[10]:


data.info()


# In[11]:


data['Marital Status'].unique()


# In[12]:


data.describe()


# In[13]:


df_renamed = data.rename(columns={'Annual Income (k$)': 'Annual_Income_k', 'Spending Score (1-100)': 'Spending_Score_1_100'})


# In[14]:


print(df_renamed)


# In[15]:


df_renamed.info()


# In[16]:


data['Marital Status'].unique()


# In[17]:


data_set_1=data['Annual Income (k$)']
data_set_2=data['Spending Score (1-100)']
data_to_plot=[data_set_1,data_set_2] 
plt.boxplot(data_set_1)

plt.title("boxplot")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.show()


# In[18]:


plt.boxplot(data_set_2)


# In[19]:


plt.scatter(data_set_1,data.CustomerID) 
plt.title("Range of Income")
plt.xlabel("Annual Income (k$)")
plt.ylabel("CustomerID)")
plt.show()


# In[20]:


plt.scatter(data_set_2,data.CustomerID) 
plt.title("Range of Spending")
plt.xlabel("Spending Score (1-100))")
plt.ylabel("CustomerID")
plt.show()


# In[50]:


X1=df_renamed.Annual_Income_k
X2=df_renamed.Spending_Score_1_100
X=[X1,X2]


# In[22]:


scaler = MinMaxScaler()
model=scaler.fit(X)
scaled_data = model.transform(X)
print(scaled_data)


# In[23]:


scaled_data.shape


# In[24]:


reshaped_array = scaled_data.T


# In[25]:


reshaped_array.shape


# In[26]:


#column_names=['Annual Income (k$)','Spending Score (1-100))']
reshaped_array= pd.DataFrame(reshaped_array,columns=['Annual Income (k$)','Spending Score (1-100))'])
#print(scaled_data.columns)


# In[27]:


reshaped_array.shape


# In[28]:


reshaped_array.info()


# In[29]:


np.round(reshaped_array.describe(),1)


# In[30]:


np.round(data.describe(),1)


# In[31]:


reshaped_array.head()


# In[32]:


plt.scatter(X1,X2) 
plt.title("Range of Spending")
plt.xlabel("Spending Score (1-100))")
plt.ylabel("CustomerID")
plt.show()


# In[33]:


sns.kdeplot(data['Spending Score (1-100)'])


# In[34]:


sns.kdeplot(reshaped_array['Spending Score (1-100))'])


# In[35]:


sns.kdeplot(reshaped_array['Annual Income (k$)'])


# In[36]:


sns.kdeplot(data['Annual Income (k$)'])


# In[37]:


sns.scatterplot(x=data['Spending Score (1-100)'],y=data['Annual Income (k$)'],hue=data['Gender'])


# In[39]:


print(reshaped_array)


# In[76]:


m=data[['Spending Score (1-100)','Annual Income (k$)']]


# In[77]:


wcss = [] 
for i in range(1, 11): 
    km = KMeans(n_clusters = i)
    km.fit(m) 
    wcss.append(km.inertia_)


# In[78]:


wcss


# In[79]:


plt.plot(range(1,11),wcss)


# In[81]:


U=m.iloc[:,:].values
km = KMeans(n_clusters =5)
y_mean=km.fit_predict(U)


# In[82]:


y_mean


# In[83]:


U[y_mean ==0]


# In[86]:


plt.scatter(U[y_mean == 0,0], U[y_mean == 0,1],color='b')
plt.scatter(U[y_mean == 1,0], U[y_mean == 1,1],color='r')
plt.scatter(U[y_mean == 2,0], U[y_mean == 2,1],color='g')
plt.scatter(U[y_mean == 3,0], U[y_mean == 3,1],color='pink')
plt.scatter(U[y_mean == 4,0], U[y_mean == 4,1],color='yellow')


# In[95]:


sns.scatterplot(x=data['Spending Score (1-100)'],y=data['Annual Income (k$)'],hue=y_mean,palette='tab20',s=100)

