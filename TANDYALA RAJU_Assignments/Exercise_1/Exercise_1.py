#!/usr/bin/env python
# coding: utf-8

# In[5]:


# Write a program that prints "Hello, World!" to the screen.

print("Hello World!")


# In[8]:


# Create variables of different data types (string, integer, float, and list) and print their values.

st = "321"
num = int(22)
f = float(24)
print(st)
print(type(st))
print(num)
print(type(num))
print(f)
print(type(f))
l=[1,2,3]
print(l)
print(type(l))


# In[9]:


# Write a program that takes two numbers as input and performs addition, subtraction, multiplication, and division.


num1 = int(input("enter the first number :"))
num2 = int(input("enter the second number :"))
#Addtion
Add = num1+num2
print("Addition of two numbers is :",Add)
#Subtraction
Sub = num1-num2
print("Subtraction of two numbers is :",Sub)
#Multiplication
Mul = num1*num2
print("Multiplication of two numbers is :",Mul)
#Division
Div = num1/num2
print("Division of two numbers is :",Div)


# In[10]:


# Write a program that takes a string input and prints it in reverse order.

alpha = input("enter the string : ")
print(alpha[::-1])


# In[2]:


# Write a program that takes a list of numbers, sorts it, and prints the sorted list.

num =list(map(int,input("enter the numbers :").split()))
print("Entered list : ",num)
sort = sorted(num)
print("List of numbers after sorting :",sort)


# In[4]:


# Write a program that takes an integer input and prints whether it is even or odd.

num = int(input("enter the number :"))
if num%2==0:
      print("even number ")
else:
      print("odd number ")


# In[6]:


# Write a program that prints the numbers from 1 to 20 using a for loop.

num = 20
for i in range(1,num+1):
      print(i,end=" ")


# In[2]:


# Write a function that takes a number as input and returns its factorial.

def factorial(num):
    if num==0 | num ==1:
        return 1
    else:
        return factorial(num-1)*num
num = int(input("enter the number :"))
print(factorial(num))


# In[3]:


# Write a program that creates a dictionary with keys as numbers and values as their cubes, then prints the dictionary

di={}
num = int(input("enter the number :"))
for i in range(num):
      di[i]=i**3
print(di)


# In[4]:


# Write a program that reads from a text file and prints its content to the screen.

with open("C:/Users/RAJU TANDYALA/Desktop/nit.txt") as nit:
    text = nit.read()
print(text)


# In[5]:


# Write a program that generates a list of even numbers from 1 to 50 using list comprehension

Even_Numbers = [i for i in range(1,51) if i%2==0]
print(Even_Numbers)


# In[9]:


# Write a program that handles division by zero using try-except.

try:
    res = 1/0
    print(res)
except ZeroDivisionError:
    print("zero division error")
else:
    print(res)
finally:
    print("end")


# In[10]:


# Define a class called Candidate with attributes name and age. Create an object of the class and print its attributes

class Canditate:
    def __init__(self):
        self.name = "raghuram"
        self.age = 37
c =Canditate()
print(c.name)
print(c.age)


# In[11]:


# Write a program that checks if a number is prime.

def isprime(num):
    for i in range(2,num):
        if num%i==0:
              return "Composite"
        else:
              return "prime"
num = int(input("enter the number :"))
print(isprime(num))


# In[12]:


# Write a program that combines two lists into a dictionary.

l1=[1,2,3,4,5]
l2=[6,7,8,9,0]
di={l1[i]:l2[i] for i in range(len(l1))}
print(di)


# In[13]:


d = {l1: l2[i] for i, l1 in enumerate(l1)}
print(d)


# In[17]:


list1 = [1, 2, 3, 4]
list2 = ['a', 'b', 'c', 'd']
z = dict(zip(list1, list2))
print(z)


# In[16]:


from itertools import zip_longest
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c', 'd']
zi = list(zip_longest(list1, list2, fillvalue=None))
print(zi)

