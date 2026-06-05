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












