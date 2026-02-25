#---------- Basic Level-------------
# 1. create Variables
# int=10
# float=3.14
# compl=3+2j
# bool=True
# list=[1,2,3,4,5]
# tuple=(21,42,63,44,75)
# set={13,21,35,45}
# frozenset=({1,42,34,56})
# dict={"name" : "shamna",
#       "course" :"web development"}
# range=range(10)


# 2. Data Types
# a = 10
# b = 10.0
# print(type(a) == type(b))
# x = (5)
# y = (5,)
# print(type(x))
# print(type(y))

# 3.Create a variable and change its type from int → string → float.
# val=3
# x=str(val)
# y=float(x)
# print(type(val))
# print(type(x))
# print(type(y))

# 4.Create a list with duplicate values.
# num=[1,2,2,3,4,4,5]
# val=set(num)
# print(val)

# 5.Create a dictionary with:
# dict={"name":"shamna",
#       "age":22,
#       "is_Student":True}
# print(type(dict))

# 6.Create a frozenset and try modifying it.
# frozen=({1,2,3,4,4,5})
# a=frozen.intersection({6})
# print(a)

# 7.Create a range from 1 to 10.
# r=range(1,11)
# print(list(r))

# for i in range(11):
#     print(i)

# print(list(range(2,11,2)))
# a = True
# b = 1
# print(a == b)
# print(a is b)

# ----------Operators----------
#  1.Arithmetic

# calculate
# a=3
# b=10
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
# print(a**b)


# Find whether a number is even or odd using %.
# num=26
# if num % 2==0:
#    print("even")
# else:
#    print("odd")
# print("even" if num %2==0 else "odd")

# print(2 ** 3 ** 2)

# 2.Comparison--------------
# Compare two numbers and print which is greater
# a=10
# b="20"
# if a>b:
#     print("a is greater")
# else:
#     print("b is greater")
# print (type(a))
# print(type(b))
# print(5 > 3 > 1)
# print(5 > 3 < 4)
# print(5 > 3 > 4)

# 3. Logical -----------

# Check if a number is between 10 and 50.
# a=18
# if a>10 and a<50:
#     print("True")
# else:
#     print("False")

# age=20
# if age>18 and age<60:
#     print("salary 20000")
# else:
#     print("not eligible")
# print(True and False or True)

# MemberShip------------
# 1. Check if value exists inside:
# a=[1,3,4,5,2]
# b=(1,2,3,4,5)
# c={1,2,4,5,3}
# d={"num":[1,2,3]}
# print(3 in a)
# print(3 in b)
# print(3 in c)
# print("num" in d)

# ------------Conditional Statement------------
# Basic-----
# 1.Check if a number is positive.
# Check if a number is negative.
# Check if a number is zero

# a=9
# if a %2==0:
#     print("even")
# else:
#     print("odd")

# a=9
# b=5
# if a>b :
#     print(a,"is greater")
# else:
#     print(b," is greater")

# if -elif-else----
# score=92
# if score>=90:
#     print("A+")
# elif score>=80 and score<90:
#     print("B+")
# elif score >=70 and score<80:
#     print("C+")
# else:
#     print("fail")


# divisible-----
# num=10
# if num%3==0 and num %5==0:
#     print("Both are divisible")
# elif num%3==0 :
#     print("divisible by 3")
# elif num%5==0:
#     print("divisible by 5")
# else:
#     print("none")

# Triangle---------
# a=14
# b=14
# c=14
# if a==b and b==c and c==a:
#     print("Equilateral")
# elif a==b or b==c or c==a:
#     print("Isosceles")
# else:
#     print("Scalene")

# Salary Tax-----------
# salary=600000
# if salary<200000:
#    tax=0
# elif salary<=500000:
#     tax=salary *.05
# elif salary<=1000000 :
#    tax=salary *.10
# else:
#    tax=salary*.20
# print(tax)

# a = True
# b = False
# print(a and b or a)

# a = 10
# b = 20
# a = b
# b = 30
# print(a, b)

# x = 5
# if x > 3:
#     if x < 10:
#         print("A")
#     else:
#         print("B")
# else:
#     print("C")

