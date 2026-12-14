#!/usr/bin/env python
# coding: utf-8

# Loop performance comaprison
# list comprehention vs for loop

# In[1]:


%timeit [x**2 for x in range(100000)]

# %timeit [x**2 for x in range(100000)]

# In[2]:


def loop_version():
    result = []
    for x in range(100000):
        result.append(x**2)
        return result
%timeit loop_version()


# list comprehention is faster 
# 203 ns ± 7.02 ns per loop (mean ± std. dev. of 7 runs, 1,000,000 loops each) vs 
# 6.83 ms ± 62.2 μs per loop (mean ± std. dev. of 7 runs, 100 loops each)
# 

# 
