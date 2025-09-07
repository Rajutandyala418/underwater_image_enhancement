#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Write a function that returns the prime factors of a given integer.

def prime_factors(num):
    factors = []
    i = 2
    while i * i <= num:
        if num % i == 0:
            factors.append(i)
            while num % i == 0:
                num //= i
        else:
            i += 1
    if num > 1:
        factors.append(num)
    return list(factors)
num = int(input("enter the integer : "))
print(prime_factors(num))


# In[2]:


# Write a program that multiplies two matrices (2D lists) and prints the result.

import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
result = np.matmul(A, B)
print(result)


# In[3]:


result = np.dot(A, B)
print(result)


# In[4]:


result = A @ B
print(result)


# In[5]:


def multiply_matrices(A, B):
    rows_A, cols_A = len(A), len(A[0])
    rows_B, cols_B = len(B), len(B[0])
    if cols_A != rows_B:
        return "Matrix multiplication not possible"
    result = [[sum(A[i][k] * B[k][j] for k in range(cols_A)) for j in range(cols_B)] for i in range(rows_A)]
    return result
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
print(multiply_matrices(A, B))


# In[6]:


# Write a function that generates the first n numbers in the Fibonacci sequence.

def fibonacci_recursive(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        series = fibonacci_recursive(n - 1)
        series.append(series[-1] + series[-2])
        return series
num = int(input("enter the integer : "))
print(fibonacci_recursive(num))


# In[7]:


# Write a function that checks if a given string is a palindrome.

def palindrome(str1):
    if str1==str1[::-1]:
        return "given string is palindrome"
    else:
        return "given string is not palindrome"
str1=input("enter the string : ")
print(palindrome(str1))


# In[8]:


# Write a function that checks if two strings are anagrams
def anagrams(str1,str2):
    if sorted(str1)==sorted(str2):
        return "given strings are anagrams"
    else:
        return "given strings are not anagrams"
str1 = input("enter the string 1 : ")
str2 = input("enter the string 2  :")
print(anagrams(str1,str2))


# In[9]:


# Write a program that uses regular expressions to validate an email address.

from email_validator import validate_email, EmailNotValidError
def check_email(email):
    try:
        validate_email(email)
        return "Valid Email"
    except EmailNotValidError:
        return "Invalid Email"
email = input("Enter the email: ")
print(check_email(email))


# In[10]:


import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
email = input("Enter the email: ")
if validate_email(email):
    print("Valid email address")
else:
    print("Invalid email address")


# In[12]:


# Implement a binary search algorithm that searches for an element in a sorted list.

def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid 
        elif arr[mid] < target:
            low = mid + 1 
        else:
            high = mid - 1 
    return -1
arr = list(map(int,input("enter the elements in sorted order : ").split()))
target = int(input("enter the target element"))
print(binary_search(arr, target)) 


# In[1]:


# Write a decorator function that logs the execution time of a function.

import time
def time_logger(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        print("start time : ",start)
        result = func(*args, **kwargs)
        end = time.time()
        print("ending time :",end)
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper
@time_logger
def sum_of_n_numbers(n):
    count =0
    for i in range(n):
         count = count + i
    return  count
num=int(input("enter the integer :"))
print(sum_of_n_numbers(num))


# In[2]:


# Write a program that scrapes data from a website and saves it to a file.

import requests
from bs4 import BeautifulSoup
url = "https://en.wikipedia.org/wiki/National_Institute_of_Technology,_Warangal"
response = requests.get(url)
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    data = [h2.text for h2 in soup.find_all("h2")]
    with open("C:/Users/RAJU TANDYALA/Desktop/nitwiki.txt", "w") as file:
        for line in data:
            file.write(line + "\n")
    print("Data successfully requested and saved successfully ")
else:
    print("Failed to retrieve the webpage. Status code:", response.status_code)


# In[16]:


#  Write a program that applies basic image processing techniques 

import cv2
import matplotlib.pyplot as plt
image = cv2.imread("C:/Users/RAJU TANDYALA/Desktop/nitw.jfif")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.title("Original Image")
plt.imshow(image)
plt.show()


# In[18]:


# Blurred Image 

import cv2
import matplotlib.pyplot as plt
image = cv2.imread("C:/Users/RAJU TANDYALA/Desktop/nitw.jfif")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
plt.title("Blurred Image")
plt.imshow(blurred)
plt.show()


# In[19]:


# Edge Detection

import cv2
import matplotlib.pyplot as plt
image = cv2.imread("C:/Users/RAJU TANDYALA/Desktop/nitw.jfif")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blurred, 100, 200)
plt.title("Edge Detection Image :")
plt.imshow(edges)
plt.show()

