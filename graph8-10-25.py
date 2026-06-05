# -*- coding: utf-8 -*-
"""
Created on Wed Oct  8 18:05:38 2025

@author: sumed
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#create the dataframe
data={
      'person name':['Rob','Tom','Xi','Mohan','Pooja','Sofiya'],
      'credit score':[750,310,475,600,820,780],
      'income':[80000,32000,70000,65000,550000,75000],
      'age':[32,45,33,51,35,31],
      'loan approved?':['Y','N','Y','N','Y','Y']}

df=pd.DataFrame(data)

df['log_income']=np.log(df['income'])

plt.figure(figsize=(10,6))

plt.bar(df['person name'],df['income'],color='skyblue',label='Original Income')

plt.bar(df['person name'],df['log_income']*10000,color='orange',alpha=0.7,label='log(income)x10000')

plt.xlabel('person name')
plt.ylabel('Income')
plt.title('Original vs log-Transformed Income')
plt.legend()
plt.grid(True,linestyle='--',alpha=0.5)
plt.tight_layout()
plt.show()
#################################
















