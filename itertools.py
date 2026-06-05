# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 09:10:30 2025

@author: sumed
"""

lst=[]
for num in range(0,20):
    lst.append(num)
print(lst)
###3#

#######
names=['dada','mama','kaka']
lst=[name.capitalize() for name in names]
print(lst)
###################
#list comprehension with if statement
def is_even(num):
    return num%2==0
lst=[num for num in range(10) if is_even(num)]
print(lst)

#############
#list comprehension:
evens=[num for num in range(10) if num%2==0]

#Generator expression:
sum_evens= sum(num for  num in range(10) if num %2==0)

####################
#how to write for inside  for in list comprehension
lst=[f"{x}:{y}" for x in range(3) for y in range(3)]
print(lst)
################
#set comprehension
set_one={x for x in range(3)}
print(set_one)
###################
#Dictionary comprehension
dict={x:x*x for x in range(3)}
print(dict)
###################
#generator
#it is another way of creating iterators
#in a simple way where
#it uses the keyword "yeild"
#
#
gen=(x for x in range(3))
print(gen)
for num in gen:
    
     print(num)
############
gen=(x
     for x in range(3)
     
     )
next(gen)
############
gen=(x for x in range(3))
next(gen)
next(gen)  
###########
#function which returns multiple values
#when you call a regular function -> it euns immediately and return
# a value.
#when you call a genrator function( a function with yield)->
#it doesnt run immediately instead it returns a generator object
#you then use next() or loop (for,etc)to iterate through
#the values it yields one by one.

def range_even(end):
    for num in range(0,end,2):
        yield num
        
range_even(6)
for num in range_even(6):
    print(num)
###################
#now instead of using for loop we can write our own generator
gen=range_even(6)
next(gen)
next(gen)

#############
#let us hide the password entered on screen
#chaining generators
def lengths(itr):
    for ele in itr:
        yield len(ele)
def hide(itr):
    for ele in itr:
        yield ele*'*'
     
passwords=["not-good","give'm-pass","00100=100"]

for password in hide(lengths(passwords)):
    print(password)
   
###############
#Enumerate
#printing list with index
lst=["milk","Egg","Bread"]
for index in range(len(lst)):
    print(f'{index+1} {lst[index]}')
#######
#same code can be implemented using enumerate
lst=["milk","Egg","Bread"]
for index,item in enumerate(lst,start=1):
    print(f"{index} {item}")
###############
#use of zip function
name=['dada','mama','kaka']
info=[9850,6032,9785]
for nm,inf in zip(name,info):
    print(nm,inf)
###########3  
#use of the zip function with a mismatched list
name=['dada','mama','kaka','baba']
info=[9850,6032,9785]
for nm,inf in zip(name,info):
    print(nm,inf)
#it will not display  excess mismatch items in the name
#i.e baba   
#######
#Zip_longest
from itertools import zip_longest
name=['dada','mama','kaka','baba']
info=[9850,6032,3297]
for nm,inf in zip_longest(name,info):
    print(nm,inf)
####################
#use of fill  value instead of none
from itertools import zip_longest
name=['dada','mama','kaka','baba']
info=[9850,6032,9785]
for nm,inf in zip_longest(name,info,fillvalue=0):
    print(nm,inf)
####################### 
import pandas as pd
f1=pd.read_csv('buzzers.csv')
f1=pd.read_csv('c:/3-advance')
#########################
#reading CSV data as lists
import csv
with open('C:/3-advance python/buzzers.csv') as raw_data:
    for line in csv.reader(raw_data):
        print(line)
#############################
#reading csv data as dictionaries
import csv
with open('buzzers.csv') as raw_data:
    for line in csv.DictReader(raw_data):
        print(line)
###################################
with open('buzzers.csv') as data:
    ignore=data.readline()
    for line in data:
        flights=line.strip().split(",")
        print(flights)
#########################################
file_name="c:/3-advance python/sample_utf8.txt"

try:
    with open(file_name,"r",encoding="utf-8")as f:
        data=f.read()
        print("file read successfully!\n")
        print(data)
except FileNotFoundError:
    print(f"file not found:{file_name}")
except UnicodeDecodeError:
    print(f"Could not decode '{file_name}' using UTF-8.")
#########################################
file_name="c:/3-advance python/sample_utf16.txt"
try:
    with open(file_name,"r",encoding="utf-16") as f:
        data=f.read()
        print("file read successfully!\n")
        print(data)
except FileNotFoundError:
    print(f"file not found:{file_name}")
except UnicodeDecodeError:
    print(f"Could not decode '{file_name}' using UTF-16.")

#################
file_name="c:/3-advance python/sample_Latin1.txt"

try:
    with open(file_name,"r",encoding="latin1 ")as f:
        data=f.read()
        print("file read successfully!\n")
        print(data)
except FileNotFoundError:
    print(f"file not found:{file_name}")
except UnicodeDecodeError:
    print(f"Could not decode '{file_name}' usinglatin1."
          )
##############
file_name="c:/3-advance python/sample_ascii.txt"

try:
    with open(file_name,"r",encoding="ascii") as f:
        data=f.read()
        print("file read successfully!\n")
        print(data)
except FileNotFoundError:
    print(f"file not found:{file_name}")
except UnicodeDecodeError:
    print(f"Could not decode '{file_name}' using ascii.")

##############################
#pre-requisite to decorators
def plus_one(number):
    number1=number+1
    return number1
plus_one(5)
################
#defining functions inside other functions
def plus_one(number):
    def add_one(number):
        number1=number+1
        return number1
    result=add_one(number)
    return result
plus_one(5)
##################################
#passing functions as arguments
def plus_one(number):
    result1=number+1
    return result1
def function_call(function):
    result=function(5)
    return result
function_call(plus_one)
##############################
#function returning other function
def hello_function():
    def say_hi():
        return "Hi"
    return say_hi

hello=hello_function()
hello()
#always remember when you call hello_function()
#directly then it will display object not hi
#therefore you need to assign it to hello first
#then call hello() function
##################################3
#need for decorators
import time
def calc_square(numbers):
    start=time.time()
    result=[]
    for number in numbers:
        result.append(number*number)
        end=time.time()
        total_time=(end-start)*1000
        print(f"Total time for execution square is{total_time}")
        return result

def calc_cube(numbers):
    start=time.time()
    result=[]
    for number in numbers:
        result.append(number*number*number)
    end=time.time()
    total_time=(end-start)*1000
    print(f"Total time for execution cube is {total_time}")
    return result

array=range(1,1000000)
out_square=calc_square(array)
out_cube=calc_cube(array)

##################################
#python decorator is a function
#that takes in a function and
#return it by adding some functionality
def say_hi():
    return 'hello there'
def uppercase_decorator(function):
    def wrapper():
        func=function()
        make_uppercase =func.upper()
        return make_uppercase
    return wrapper
decorate = uppercase_decorator(say_hi)
decorate()

#However, python provides a much easier way
#for us  to apply decorators.
#we simply use the @ symbol before
#the function we'd like to decorate.
#######################
def uppercase_decorator(function):
    def wrapper():
        func= function()
        make_uppercase=func.upper()
        return make_uppercase
    return wrapper
@uppercase_decorator
def say_hi():
    return 'hello there'
say_hi()
############################
def split_string(function):
    def wrapper():
        func=function()
        splitted_string=func.split()
        return splitted_string
    return wrapper
def uppercase_decorator(function):
    def wrapper():
        func=function()
        make_uppercase=func.upper()
        return make_uppercase
    return wrapper
@split_string        
@uppercase_decorator 
def say_hi():
    return 'hello there'
say_hi()
####################################
import time    
def time_it(func):
    #this is a decorator that takes another function
    def wrapper(*args,**kwargs):
        #*args and **kwargs allow wrapper
        start=time.time()
        result=func(*args,**kwargs)
        end=time.time()
        print(func.__name__+"took"+
              str((end-start)*1000)+"mil sec")
        return result
    return wrapper
@time_it
def calc_square(numbers):
    result=[]
    for number in numbers:
        result.append(number*number)
    return result

@time_it
def calc_cube(numbers):
    result=[]
    for number in numbers:
        result.append(number*number*number)
    return result
array=range(1,100000)
out_square=calc_square(array)
out_cube=calc_cube(array)    
#################################
       







































































































     
    
        




























