#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import sys
get_ipython().system('{sys.executable} -m pip install pandas scipy')


# In[16]:


import pandas as pd
import numpy as np
from scipy import stats
from scipy.stats import ttest_ind


# In[17]:


df = pd.read_csv("student-mat.csv")


# In[18]:


data1 = df.select_dtypes(include='number').iloc[:, 0]


# In[19]:


data2 = df.select_dtypes(include='number').iloc[:, 1]


# In[20]:


t_value, p_value = ttest_ind(data1, data2)


# In[21]:


print("T-Value:", t_value)
print("P-Value:", p_value)


# In[23]:


if p_value <= 0.05:
    print("Significant difference")
else:
    print("No significant difference")



# In[ ]:




