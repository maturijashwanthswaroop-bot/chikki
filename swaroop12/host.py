# #1
# def greet():
#     print("welcome to python function")
# greet()
# def greet_user(name):
#     print("Hello,",name)
# greet_user('Heroine')
# def add(a,b):
#     print("SUM:",a+b)
#     add(5,10)
# def introduce(name,age):
#     print(f"my name is {name} and Iam {age} years old")
# introduce(name = "Hero",age = 17)
# X = 100
# #2
# def func():
#     y= 50
#     print("inside function,X =",X)
#     print("inside function,Y =",y)
# func()
# print ("outside function,X =" ,X)
# num1 =int(input("Enter a number:"))
# num2 =int(input("Enter a number"))
# def mul(a,b):
#     print("mul:",a*b)
# mul(num1,num2)
# num =int(input("Enter a number:"))
# #3
# def even():
#     if num % 2 == 0:
#         Print(num," is even")
#     else:
#         print(num,"is odd")
# even()
# #4
# num1 = int(input("Enter a number:"))
# def fac(n):
#     result = 1
#     for i in range (1,n+1):
#         result *= i
#         return result
#     print(fac(num1))  
# print("factorial:",) 
# #4
# num1 =int(input("Enter a:"))
# num2 =int(input("Enter b:"))
# num3 =int(input("Enter c:"))
# def number():
#     if num1 > num2 and num1 >num3:
#         print(num1," is greater")
#     elif num2 > num1 and num2 >num3:
#         print (num2," is greater")
#     else:
#         print(num3,"is greater")
# number()
# #5
# str = input("Enter string:")
# def reverse(s):
#     return s[::-1]
# print(reverse(str))
# #6
# let=str(input("Enter letter:"))
# letter = ('a','e','i','o','u')
# def vow():
#     if let in letter:
#         print(let,"is vowel")
#     else:
#         print(let,"is not vowel")
# vow()
# def count_vowels(word):
#     vowels="aeiouAEIOU"
#     count=0
#     for char in word:
#         if char in vowels:
#             count+=1
#     return count
# print(count_vowels("jashwanth swaroop . MATURI"))
# handling zero division error
# try :
#     X = 10/0
# except ZeroDivisionError:
#     print("X cannot divide by zero")
# finally:
#     print("program ended")
# multiple exceptions
# try : 
#     num = int("abc")
#     result = 10/0
# except ValueError :
#     print("X in valid number")
# except ZeroDivisionError : 
#     print ("X cannot divided by zero")
# finally :
#     print(":done")
# catch any exception
# try : 
#     f = open("data.txt")
# except Exception as e:
#     print("Error:",e)
# finally : 
#     print("file handling attempted")