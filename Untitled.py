#!/usr/bin/env python
# coding: utf-8

# In[11]:


import sys
get_ipython().system('{sys.executable} -m pip install ydata-profiling')


# In[12]:


from ydata_profiling import ProfileReport


# In[13]:


import sys
get_ipython().system('{sys.executable} -m pip install --upgrade jupyter ipywidgets')


# In[18]:


import pandas as pd


# In[15]:


from ydata_profiling import ProfileReport


# In[19]:


df = pd.read_csv('titanic.csv')


# In[20]:


df.head()


# In[21]:


from ydata_profiling import ProfileReport
prof = ProfileReport(df)
prof.to_file(output_file='output.html')


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




