# -*- coding: utf-8 -*-
"""
Created on Fri Oct 10 11:10:40 2025

@author: sumed
"""
with open('c:/3-advance python/pi_digits.txt','r') as file:
    #the open() function needs
    #one argument: the name of the file you want to open
    contents=file.read()
print(contents)
#observe the extra line at the end of output
###########################
#to avoid this rstrip() method is used
with open('c:/3-advance python/pi_digits.txt') as file_object:
    contents=file_object.read()
print(contents.rstrip())
###################
#instead writing absolute path in open you can define file_path
file_path='c:/3-advance python/pi_digits.txt'
with open(file_path) as file_object:
    contents=file_object.read()
print(contents.rstrip())
#################
#Reading line by line
filename='c:/3-advance python/pi_digits.txt'
with open(filename) as file_object:
    for line in file_object:
        print(line)
#We again use the with syntax to let python open and close
#the file properly.
###############################
#These  blank lines appear because an invisible newline
#character is at  the end of each line in the text file
#using rstrip() on each line in
#the print() call eliminates these extra blank lines:
filename='c:/3-advance python/pi_digits.txt'
with open(filename) as file_object:
    for line in file_object:
        print(line.rstrip())

########################
text="मी AIGenius मध्ये skilling करत आहे आणि मला skilling करण्याचा आनंद होत आहे"
#save as utf-8
with open('sample_utf8.txt','w',encoding='utf-8') as f:
    f.write(text)
    
#save as utf-16
with open('sample_utf16.txt','w',encoding='utf-16') as f:
    f.write(text)
    
#save as latin-1
with open('sample_latin1.txt','w',encoding='latin-1',errors='replace') as f:
    f.write(text)

##########
with open('c:/3-advance python/sample_utf8.txt','r',encoding='utf-8') as f:
    data=f.read()
    print("UTF-8 Read:\n",data)


with open('c:/3-advance python/sample_utf16.txt','r',encoding='utf-16') as f:
    data=f.read()
    print("UTF-16 Read:\n",data)


with open('sample_latin1.txt','r',encoding='latin-1',errors='replace') as f:
    data=f.read()
    print("Latin-1 Read(with replacement):\n",data)

###############
#Byte order Mark --BOM
#handling exception for cross encoding
text="मी AIGenius मध्ये skilling करत आहे आणि मला skilling करण्याचा आनंद होत आहे"
with open('handling_encoding.txt','w',encoding='utf-8') as f:
    f.write(text)
#ASCII with error handling  
try:
    with open('handling_encoding.txt','r',encoding='ascii') as f:
        data=f.read()
        print("ASCII Read:\n",data)
except UnicodeDecodeError as e:
    print("ASCII Read Failed:",e)
    
######################
with open('handling_encoding.txt','r',encoding='utf-8') as f:
    print(f.read())

##########################
#detect encoding Automatically
#you can use the charset library to guess
#file enciding:
import chardet
with open('handling_encoding.txt','rb') as f:
    result = chardet.detect(f.read())
    print(f"Detected encoding:{result['encoding']}")
#rb=read in binary mode
#############3
#path Handling with os.path or pathlib
from pathlib import Path

file_path=Path("c:/3-advance python/pi_digits.txt")
with file_path.open(encoding='utf-8') as file_object:
    contents=file_object.read()
    print(contents.rstrip())
##################
#context managers for writing Temp or processed files
#you can use tempfile or store interim results like processed text:
import tempfile
with tempfile.NamedTemporaryFile(delete=False,mode='w',encoding='utf-8') as temp_file:
    temp_file.write("Cleaned and processed data here.\n")
##############
#exception handling
a=10
b=0
result=a/b
#########
#Zero Division Error
try:
    result=a/b
except ZeroDivisionError:
    print("cannot divide by zero!")
 #########################
#IndexError
numbers=[1,2,3]
print(numbers[5])
############
try:
    print(numbers[5])
except IndexError:
    print("Index out of range!")
##################
#handling exceptions without naming them
try:
    numerator=50
    denom=int(input("Enter the denominator"))
    quotient=(numerator/denom)
    print("Division performed successfully")
except ValueError:
    print("only INTEGERS should be entered")
except:
    print("OOPS.....SOME EXCEPTION RAISED")
##############
#handling exception using try ..except..else
try:
    numerator=50
    denom=int(input("Enter the denominator:"))
    quptient=(numerator/denom)
    print("Division performed successfully")
except ZeroDivisionError:
    print("Denominator as ZERO is not allowed")
except ValueError:
    print("only INTEGERS should be entered")
else:
    print("The result of division operartion is",quotient)
    
##############
try:
    numerator=50
    denom=int(input("Enter the denominator:"))
    quptient=(numerator/denom)
    print("Division performed successfully")
except ZeroDivisionError:
    print("Denominator as ZERO is not allowed")
except ValueError:
    print("only INTEGERS should be entered")
else:
    print("The result of division operartion is",quotient)
finally:
    print("OVER AND OUT")
############
#file found error
with open('c:/3-advance python/pi_digits.txt','r') as file:
    contents=file.read()
print(contents.rstrip())

try:
    with open("c:/3-advance python/pi_digits1.txt","r") as file:
        contents=file.read()
except FileNotFoundError:
    print("File not found!")
#############
#attribute error
obj=None
print(obj.some_attribute)
########
if obj is not None:
    print(obj.some_attribute)
else:
    print("object is NOne!")
###########
#memory Error
huge_list= [1]*(10**10)
#######
#handling using generator
def generate_numbers():
    for i in range(10**10):
        yield i
gen=generate_numbers()
print(next(gen))       
###############3
#recursive function
import sys
sys.setrecursionlimit(1000)

def safe_recursive_function(depth=0,max_depth=10):
    if depth>=max_depth:
        return"Done"
    return safe_recursive_function(depth+1,max_depth)
print(safe_recursive_function())

################
#use case
balance=500
def withdraw(amount):
    global balance
    try:
        if not isinstance(amount,(int,float)):
            raise TypeError("Invalid amount type! please enter a number.")
        if amount<=0:
            raise ValueError("withdrawal amount must be grater than zero")
        if amount>balance:
            raise ValueError("Insuffient balance!")
        balance-= amount
        print(f"withdrawal successful! New balance:${balance:.2f}")
    except TypeError as e:
        print(f"Error:{e}")
    except ValueError as e:
        print(f"Transaction Failed:{e}")
    except Exception as e:
        print(f"Unexceped Error:{e}")
#---Test case----
withdraw(100)
withdraw("fifty")
withdraw(-50)
withdraw(1000)
###########
'''
user input validation (age verification)
A system that asks for the users age and ensures:
    the input is a valid number
the user is at least  years old to proceed

'''

def get_user_age():
    try:
        age=int(input("Enter your age:"))
        if age<0:
            raise ValueError("Age cannot be negative!")
        elif age<18:
            raise ValueError("You must be at least 18 years old to proceed.")
        print("Access granted!")
    except ValueError as e:
        print(f"Invalid input:{e}")
    except Exception as e:
        print(f"Unexcepted Error:{e}")
get_user_age()
Test Case 1: Valid adult age
Input:25
Excepted Output: Access granted!
Reasoning:Age is valid and >=18.

Test Case 2: Underage input
Input:17
Excepted output:Invalid input:you must be at least 18 years old to proceed.
Reasoning :user is below the required age threshold.

Test Case 3: Negative age
Input:"-3"
Excepted Output:Invalid input:Age cannot be negative!
Reasoning:Age cant be negative,raises ValueError.

test Case 4:Non-integer input
Input:'abc'
Excepted output:invalid input:invalid literal for int() with base 10:'abc'
Reasoning:Input cant be converted to int,triggers ValueError.
Test Case 5:Blank inputInput=""
Excepted output:Invalid input:Invalid literal for int() with base 10:''
Reasoning:Empty input triggers conversion error.
Test Case 7:Zero age
Input:0
Excepted output:Invalid input: you ,ust be at least 18 years old to proceed.
Reasoning:Treated as underage.
Test Case 8:very high age
INput:100
Excepted
    
    















































