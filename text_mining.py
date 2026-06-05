# -*- coding: utf-8 -*-
"""
Created on Wed Oct  8 10:31:32 2025

@author: sumed
"""

import re

text1="My mobile number is 9850603297"
text2="my alternate mobile is 8530234567"
text3="My international mobile number is(124)-456-75432"
pat1='\d{10}'
mob_num=re.findall(pat1,text1)
mob_num
pat2='\(\d{3}\)-\d{3}-\d{5}'
mob_num=re.findall(pat2,text3)
mob_num
################################

import re
chat2='Hi:I have a problem with my order number  412889912'
pattern='order[^\d]*(\d*)'
matches=re.findall(pattern,chat2)
matches

import re
chat2='Hi:I have a problem with my order number  412889912'
pattern='order[^\d]*\d'
matches=re.findall(pattern,chat2)
matches

##############################
import re

chat1='Hello,I am having'

















