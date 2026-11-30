#!/usr/bin/env python
# coding: utf-8

# # Performance Comparison
# 
# ## List Comprehension vs For Loop
# 
# This notebook compares the execution time
# of list comprehension and a traditional for loop.

# 

# In[1]:


numbers = list(range(1000))


# In[ ]:





# In[2]:


get_ipython().run_line_magic('timeit', '[x * 2 for x in numbers]')


# In[ ]:





# ## Method 2: For Loop

# 

# In[3]:


def using_for_loop(numbers):
    result = []
    for x in numbers:
        result.append(x * 2)
    return result

get_ipython().run_line_magic('timeit', 'using_for_loop(numbers)')


# In[ ]:





# ## Conclusion
# 
# List comprehension is generally faster and shorter
# than a traditional for loop for creating lists.

# 
