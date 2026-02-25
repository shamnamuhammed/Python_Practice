# Scope------------------
# 1.Local-------
# def myfun():
#     x=10
#     print(x)
# myfun()

# def myfun():
#     x=20
#     def my_inner():
#         print(x)
#     my_inner()
# myfun()

# 2.global----------------
# x=10
# def myfun():
#     x=50
#     print(x)
# myfun()
# print(x)

# x = 300
# def myfunc():
#   global x
#   x = 200
#   print(x)
# myfunc()
# print(x)

# Non Local---------------
# def myfunc1():
#   x = "Jane"
#   def myfunc2():
#     nonlocal x
#     x = "hello"
#   myfunc2()
#   return x
# print(myfunc1())

# Recursion***********************
# def count_down(n):
#   if n==0:
#     return n
#   print(n)
# count_down( n -1)

# factorial-------------
# def factorial(n):
#   if n==1:
#     return 1
#   return n*factorial(n-1)

# countdown from 5--------------
# def countdown(n):
#   if n<=0:
#     print("Done")
#   else:
#     print(n)
#     countdown (n-1)
# countdown(5)

# factorial-------------
# def factorial(n):
#   if n==0 or n==1:
#     return 1
#   else:
#     return n*factorial (n-1)
# print(factorial(5))

# fibanocci----------------
# def fibanocci(n):
#   if n<=1:
#     return n
#   else:
#     return fibanocci(n-1)+fibanocci(n-2)
# print(fibanocci(7))

# recusion in list
# sum of all---------------

# def sum_list(num):
#   if len(num)==0:
#     return 0
#   else:
#     return num[0]+sum_list(num[1:])
# my_list=[1,2,3,4,5]
# print(sum_list(my_list))

# max value in list--------

# def find_max(num):
#   if len(num)==1:
#     return num[0]
#   else:
#     max_of_rest=find_max(num[1:])
#     return num[0] if num[0]> max_of_rest else max_of_rest
# my_list = [3, 7, 2, 9, 1]
# print(find_max(my_list))

# Lambda*******************************
# x=lambda a: a+10
# print(x(5))

# # lambda with map()-------------
# num=[1,2,3,4,5]
# doubled=list(map(lambda x : x*2,num))
# print(doubled)

# lambda with filter()---------------
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
# print(odd_numbers)

# lambda with sorted()-------------
# students = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]
# sorted_students = sorted(students, key=lambda x: x[1])
# print(sorted_students)


# Try  Exception-----------------
# try:
#   print(x)
# except NameError:
#   print("Variable x is not defined")
# except:
#   print("Something else went wrong")

# try:
#   print("Hello")
# except:
#   print("Something went wrong")
# else:
#   print("Nothing went wrong")


# try:
#   print(x)
# except:
#   print("Something went wrong")
# finally:
#   print("The 'try except' is finished")

# try:
#   f = open("demofile.txt")
#   try:
#     f.write("Lorum Ipsum")
#   except:
#     print("Something went wrong when writing to the file")
#   finally:
#     f.close()
# except:
#   print("Something went wrong when opening the file")


# x = "hello"

# if not type(x) is int:
#   raise TypeError("Only integers are allowed")

# Closure**************************8








# Decorator--------------------------
# def chasecase(func):
#   def inner():
#     return func().upper()
#   return inner
# @chasecase
# def myfunction():
#   return "Hello Solly"
# print(myfunction())

# __________________Oops----------------------------
# class Person:
#   def __init__(self,name,age):
#     self.name=name
#     self.age=age
# p1=Person("emil",32)
# print(p1.name)
# print(p1.age)

# class Person:
#   def __init__(self,name,age):
#     self.name=name
#     self.age=age
#   def mufun(self):
#     print("Hello "+ self.name)
# p1= Person("Linus",12)
# print(p1.name)
# print(p1.age)
# p1.age=32
# print(p1.age)

# Abstract-------------------

# from abc import ABC, abstractmethod
# class Animal(ABC):
#   @abstractmethod
#   def sound(self):
# class Dog(Animal):
#   def sound(self):
#     print("Dog says Woof")
# class Cat(Animal):
#   def sound(self):
#     print("Cat says Meow")
# d=Dog()
# d.sound()
name="shamna"
for i,char in enumerate(name):
  if i %2==0:
    print(char.upper(),end="")
  else:
    print(char.lower(),end="")