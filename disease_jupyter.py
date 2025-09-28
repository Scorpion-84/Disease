#!/usr/bin/env python
# coding: utf-8

# # Heart Disease

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os


# In[2]:


#df_hug = pd.read_csv('Dataset Disease/processed.hungarian.data')
#df_swt = pd.read_csv('Dataset Disease/processed.switzerland.data')
#df_VA = pd.read_csv('Dataset Disease/processed.va.data')
df_clv = pd.read_csv('Dataset Disease/processed.cleveland.data', na_values='?')

#print(df_hug,'\n', 'This is Hungarian data')
#print(50*'-')
#print(df_swt,'\n', 'This is Switzerland data')
#÷print(50*'-')
#÷print(df_VA,'\n', 'This is VA data')
#÷print(50*'-')
print(df_clv,'\n', 'This is Cleveland data')
print(50*'-')


# In[3]:


info_clv = df_clv.info()
print(info_clv)


# In[4]:


df_clv_new = df_clv.dropna()
print(df_clv_new)


# In[5]:


print(df_clv_new.info())


# In[6]:


print(df_clv_new.describe())


# In[7]:


print(df_clv_new.corr())


# In[18]:


# Sex

#gender_value, counts = np.unique(df_clv_new['Sex'], return_counts = True)
plt.figure()
plt.hist(df_clv_new['Sex'], label = 'Male = 1 , Female = 0')
plt.xlabel('Sex')
plt.ylabel('Count')
plt.legend()
plt.title('Count Genders', fontsize = 16, fontweight = 'bold',color = 'gray', pad = 30)
plt.show()
print('در این نمونه ، تعداد افراد مرد بررسی شده نسبت به تعداد افراد زن بررسی شده بیشتر است.')
plt.close()

#Age - CP

#sns.scatterplot(df_clv_new, x = 'Age', y = 'CP', color = 'red', label = 'Age', ax = axes[0,1], alpha = 0.5)
#sns.barplot(df_clv_new, x = 'Age', y = 'CP', color = 'lightblue', label = 'CP', ax = axes[0,1], alpha = 0.5)
#axes[0,1].set_title('CP based on Age', fontsize = 16, fontweight = 'bold', color = 'gray', pad = 30)
#axes[0,1].set_xlabel('Age', fontsize = 10, fontweight = 'bold')
#axes[0,1].set_ylabel('CP', fontsize = 10, fontweight = 'bold')
#axes[0,1].set_xlim(20,80)
#axes[0,1].grid(True)
#axes[0,1].legend(loc = 'center left')


#Age - Trestbps

#trest_mean = np.mean(df_clv_new['Trestbps'])

#Q1 = df_clv_new['Trestbps'].quantile(0.25)
#Q3 = df_clv_new['Trestbps'].quantile(0.75)
#IQR = Q3 - Q1
#lower_bound = Q1 - 1.5 * IQR
#upper_bound = Q3 + 1.5 * IQR

#sns.scatterplot(df_clv_new, x = 'Age', y = 'Trestbps', color = 'blue', label = 'Age' ,ax = axes[0,2], alpha = 0.5)
#sns.scatterplot(df_clv_new, x = 'Age', y = 'Trestbps', color = 'blue', label = 'Trestbps',ax = axes[0,2], alpha = 0.5)
#axes[0,2].set_title('Trestbps based on Age', fontsize = 16, fontweight = 'bold', color = 'gray', pad = 30)
#axes[0,2].set_xlabel('Age', fontsize = 10, fontweight = 'bold')
#axes[0,2].set_ylabel('Trestbps', fontsize = 10, fontweight = 'bold')
#axes[0,2].set_xlim(20,80)
#axes[0,2].set_ylim(80,220)
#axes[0,2].axhline(trest_mean, color = 'red', linestyle = '--', label = 'Mean')
#axes[0,2].axhline(lower_bound, color = 'yellow', linestyle = '-', label = 'lower_bound')
#axes[0,2].axhline(upper_bound, color = 'yellow', linestyle = '-', label = 'upper_bound')
#axes[0,2].legend(loc = 'lower left')


#Age - Chol

#chol_mean = np.mean(df_clv_new['Chol'])

#Q1 = df_clv_new['Chol'].quantile(0.25)
#Q3 = df_clv_new['Chol'].quantile(0.75)
#IQR = Q3 - Q1
#lower_bound = Q1 - 1.5*IQR
#upper_bound = Q3 + 1.5*IQR

#sns.scatterplot(df_clv_new, x = 'Age', y = 'Chol', color = 'blue', label = 'Age' ,ax = axes[0,3], alpha = 0.5)
#sns.scatterplot(df_clv_new, x = 'Age', y = 'Chol', color = 'blue', label = 'Chol',ax = axes[0,3], alpha = 0.5)
#axes[0,3].set_title('Chol based on Age', fontsize = 16, fontweight = 'bold', color = 'gray', pad = 30)
#axes[0,3].set_xlabel('Age', fontsize = 10, fontweight = 'bold')
#axes[0,3].set_ylabel('Chol', fontsize = 10, fontweight = 'bold')
#axes[0,3].set_xlim(20,80)
#axes[0,3].set_ylim(100,600)
#axes[0,3].axhline(chol_mean, color = 'red', linestyle = '--', label = 'Mean')
#axes[0,3].axhline(lower_bound, color = 'yellow', linestyle = '-', label = 'Lower Bound')
#axes[0,3].axhline(upper_bound, color = 'yellow', linestyle = '-', label = 'Upper Bound')
#axes[0,3].legend(loc = 'lower left')


#Age - fbs

#fbs_mean = np.mean(df_clv_new['fbs'])

#Q1 = df_clv_new['fbs'].quantile(0.25)
#Q3 = df_clv_new['fbs'].quantile(0.75)
#IQR = Q3 - Q1
#lower_bound = Q1 - 1.5*IQR
#upper_bound = Q3 + 1.5*IQR

#sns.scatterplot(df_clv_new, x = 'Age', y = 'fbs', color = 'blue', label = 'Age' ,ax = axes[0,4], alpha = 0.5)
#sns.scatterplot(df_clv_new, x = 'Age', y = 'fbs', color = 'blue', label = 'fbs',ax = axes[0,4], alpha = 0.5)
#axes[0,4].set_title('fbs based on Age', fontsize = 16, fontweight = 'bold', color = 'gray', pad = 30)
#axes[0,4].set_xlabel('Age', fontsize = 10, fontweight = 'bold')
#axes[0,4].set_ylabel('fbs', fontsize = 10, fontweight = 'bold')
#axes[0,4].set_xlim(20,80)
#axes[0,4].axhline(fbs_mean, color = 'red', linestyle = '--', label = 'Mean')
#axes[0,4].axhline(lower_bound, color = 'yellow', linestyle = '-', label = 'lower_bound')
#axes[0,4].axhline(upper_bound, color = 'yellow', linestyle = '-', label = 'upper_bound')
#axes[0,4].legend(loc = 'center left')


#Age - Restecg

#Restecg_mean = np.mean(df_clv_new['Restecg'])

#Q1 = df_clv_new['Restecg'].quantile(0.25)
#Q3 = df_clv_new['Restecg'].quantile(0.75)
#IQR = Q3 - Q1
#lower_bound = Q1 - 1.5 * IQR
#upper_bound = Q3 + 1.5 * IQR

#sns.scatterplot(df_clv_new, x = 'Age', y = 'Restecg', color = 'blue', label = 'Age' ,ax = axes[0,5], alpha = 0.5)
#sns.scatterplot(df_clv_new, x = 'Age', y = 'fbs', color = 'blue', label = 'fbs',ax = axes[0,4], alpha = 0.5)
#axes[0,5].set_title('Restecg based on Age', fontsize = 16, fontweight = 'bold', color = 'gray', pad = 30)
#axes[0,5].set_xlabel('Age', fontsize = 10, fontweight = 'bold')
#axes[0,5].set_ylabel('Restecg', fontsize = 10, fontweight = 'bold')
#axes[0,5].set_xlim(20,80)
#axes[0,5].axhline(Restecg_mean, color = 'red', label = 'Mean', linestyle = '--')
#axes[0,5].axhline(lower_bound, color = 'yellow', linestyle = '-', label = 'Lower Bound')
#axes[0,5].axhline(upper_bound, color = 'yellow', linestyle = '-', label = 'Upper Bound')
#axes[0,5].legend(loc = 'lower left')


#Age - Thalach

#thalach_mean = np.mean(df_clv_new['Thalach'])

#Q1 = df_clv_new['Thalach'].quantile(0.25)
#Q3 = df_clv_new['Thalach'].quantile(0.75)
#IQR = Q3 - Q1
#lower_bound = Q1 - 1.5 * IQR
#upper_bound = Q3 + 1.5 * IQR

#sns.scatterplot(df_clv_new, x = 'Age', y = 'Thalach', color = 'blue', label = 'Age' ,ax = axes[0,6], alpha = 0.5)
#sns.scatterplot(df_clv_new, x = 'Age', y = 'fbs', color = 'blue', label = 'fbs',ax = axes[0,4], alpha = 0.5)
#axes[0,6].set_title('Thalach based on Age', fontsize = 16, fontweight = 'bold', color = 'gray', pad = 30)
#axes[0,6].set_xlabel('Age', fontsize = 10, fontweight = 'bold')
#axes[0,6].set_ylabel('Thalach', fontsize = 10, fontweight = 'bold')
#axes[0,6].set_xlim(20,80)
#axes[0,6].set_ylim(60,220)
#axes[0,6].axhline(thalach_mean, color = 'red', linestyle = '--', label = 'Mean')
#axes[0,6].axhline(lower_bound, color = 'yellow', linestyle = '-', label = 'lower bound')
#axes[0,6].axhline(upper_bound, color = 'yellow', linestyle = '-', label = 'upper bound')
#axes[0,6].legend(loc = 'lower left')


# In[90]:


# Age - Sex

plt.figure()
male_age = df_clv_new[df_clv_new['Sex']==1]['Age']
female_age = df_clv_new[df_clv_new['Sex']==0]['Age']


plt.hist(male_age,alpha = 1, label= 'Male', bins = 20)
plt.xlabel('Age')
plt.ylabel('Count')
plt.title('Age distribution by Sex', fontsize = 16, fontweight = 'bold', color = 'gray', pad = 30)
plt.xlim(20, 90)
plt.legend()
plt.show()
print('رنج سنی مردان بین بازه 30 سال تا 80 سال است.')
print('بیشترین تعداد مردان در رده سنی 50 تا 60 سال است.')
plt.close()

plt.figure()
plt.hist(female_age, alpha = 1, label = 'Female', bins = 20, color = 'red')
plt.xlabel('Age')
plt.ylabel('Count')
plt.xlim(20, 90)
plt.legend()
plt.show()
print('رنج سنی زنان بین بازه 30 تا 80 سال است..')
print('بیشترین تعداد زنان در رده سنی بین 55 تا 65 سال است.')
plt.close()


# In[102]:


# CP

plt.figure()
plt.hist(df_clv_new['CP'], alpha = 1, label = 'CP', bins = 20, color = 'brown')
plt.xlabel('CP')
plt.ylabel('Count')
plt.legend()
plt.show()
print('بیشترین افراد نوع درد قفسه سینه شان سطح 4 (بدون علامت) است.')
plt.close()


# In[15]:


os.system('pause')

