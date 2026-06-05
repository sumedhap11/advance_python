# -*- coding: utf-8 -*-
"""
Created on Wed Oct 15 11:55:43 2025

@author: sumed
"""

div7=[n for n in range(1,1000) if n % 7==0]
print(div7)
#######
#find all of the bumbers from 1-1000 that have a 3 in them
########
three=[n for n in range(0,1000) if'3' in str(n)]
print(three)
#######33#######
#count the number of spaces in astring

some_string='the slow solid squid swam  sumptuously through the slimy swamp'
spaces=[s for s in some_string if s ==' ']
print(len(spaces))
#################
#create  alist of all the consonants in the string
#
sentence='''Yellow Yaks like yeiling and yawning and yesterday they yodled while eating yuky yams'''
result=[letter for letter in sentence if letter not in 'a,e,i,o,u" "']
print(result)
#####
'''
find the common numbers in two lists (without using a tuple or set) 
'''
list_a=[1,2,3,4]
list_b=[2,3,4,5]
common=[a for a in list_a if a in list_b]
print(common)
###########
sentence='In 1984 there were 13 instances of a protest with over 1000 people attending'
words=sentence.split()
result=[number for number in words if not number.isalpha()]
print(result)
#####333#####3
'''
given numbers
'''
result=[]
for n in range(20):
    if n %2==0:
        result.append('even')
    else:
        result.append('odd')
print(result)
#list comprehension
result=['even' if n%2==0 else 'odd'for n in range(20)]
print(result)
############3
'''
produce a list of tuples consisting of only the matching
'''
list_a=[1,2,3,4,5,6,7,8,9]
list_b=[2,7,1,12]

result=[(a,b) for a in list_a for b in list_b if a==b]
print(result)

#######
#
sentence = 'On a summer day Ramnath sonar went swimming in the sun and his red skin stung'
examine=sentence.split()
result=[word for word in examine if len(word)>=4]
                                        
print(result)
##########


















