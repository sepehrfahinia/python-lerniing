# -*- coding: utf-8 -*-
"""
Created on Sun Dec 20 19:17:56 2026

@author: PC123       
 """     
def rectangle_ares(length, width):
    return length * width

res = rectangle_ares(5, 6)

print(res)

def number_even(number):
    if number %2==0:
        return "enven"
    else:
        return "odd"
resalt = number_even(int(input("num")))

print(resalt)

def avrag_sum(number1, number2, number3):
    res1 = number1+number2+number3/3
    return res1

num1 = int(input("adad1"))
num2 = int(input("adad2"))
num3 = int(input("adad3"))
avr = avrag_sum(num1, num2, num3)
print(avr)



        
        