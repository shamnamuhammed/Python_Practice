# print ("hello")
# num=[1,2,3,4,4,5]
# unique_num=set(num)
# print(unique_num)


# d = {}
# d[frozenset({1,2,3})] = "Hello"
# print(d)
# a={frozenset({1,2}),frozenset({4,5,2})}
# print (a)


# x = True
# y = False
# print(type(x))   # <class 'bool'>

# identity Operator----------------
# a=10
# b=10
# print (a is b)

# c=[1,2,3]
# d=[1,2,3]
# print(c is d)


# membership opeator----------------
# a=[1,2,3,4,5]
# print(3 in a)
# print(6 in a)
# None=5
# print(None)

#practice Questions----------------
# num=65
# even= num %2==0
# print(even)

# num=7
# is_prime=True
# if num<=1:
#     is_prime=False
# else:
#     for i in range(2,num):
#      if num % i ==0:
#       is_prime=False


# Condition---------------------
#  if
# age=2
# if age>=18:
#     print("Adult")
# else:
#     print("Child")

# Loop------------- -----------
# for i in range(6):
#     print(i)

# for i in range(1,5,2):
#     print(i)
# total=0
# for i in range(1,11):
#     if i %2==0:
#        total +=i
#        print(total) 

# -----Right angle triangle----------
# for i in range(1,5):
#     for j in range (i):
#       print("*",end="")
#     print()

# -------Inverted Right angle triangle ------
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end="")
#     # print()

# Factorial-------------------
# n=5
# fact=1

# for i in range(1,n+1):
#     fact *=i
# print(fact)

# Muttable------------
# x=[1,2,3]
# print(x)
# x.append(4)
# print(x)

# Imutable--------------
# x=5
# print(x)
# x=x+1
# print(x)
# def change(num):
#     num+=5
#     print("inside",num)
# x=10
# change(x)
# print("outside",x)


# ShalloCopy Deep Copy----------
# import copy 
# a=[[1,2,3],[5,8,6]]
# b=a.copy()
# a.append([9,7])
# c=copy.deepcopy(a)
# print(b)
# print(c)
# print(id(a))
# print(id(b))
# print(id(a[0]))
# print(id(b[0]))

# a = [10,20]
# b = a
# a = [30,40]
# print(b)
# a = [10,20]
# b = a
# a.append(50)
# print(b)
# x = 5
# y = x
# x += 10
# print(y)
# a = [[1,2]]
# b = a.copy()
# a[0].append(3)
# print(b)


# ----------List----------
# num=[1,3,4,5,6]
# print(num[-1])

# nums = [10, 20, 30,20]
# new_list = nums + [400]
# del nums[2]

# nums.remove(20)
# nums.pop(1)
# print(nums.pop(1))
# nums[1:3] = [50, 60]
# nums.insert(1, 500)
# nums.extend([200, 300])
# print(nums)
# print(new_list)

# nums = [10, 20, 30,40]
# for i in range(len(nums)):
#     nums[i]*=2
# print(nums)
# print(range(len(nums)))
# for i in range(len(nums)-1 ):
#     if nums[i] < nums[i+1]:
#         print("Increasing")

# List comprehension-----------------
# numbers=[x for x in range(21)]
# print (numbers)

# squares=[x*x for x in range(11)]
# text="Hello World"
# vowels="aeiouAEIOU"
# result="".join([char for char in text if char  in vowels])
# print(squares)
# print(result)
# upper="".join([char.upper() for char in text])
# print(upper)

numbers=[11,22,3,3,14,5,4,4,76]
# numbers.sort(reverse=True)
# numnbers.pop(3)
# print(numbers.count(3))
# numbers.reverse()
# result=[]
# [result.append(x) for x in numbers if x  not in result]
# print(result)
# print (numbers)
# t = (10, 20, 30)
# t = (100,) + t[1:]
# print(t)
# t = (10, 20, 30)
# t = t[:2] + (99,) + t[1:]
# print(t)   # (10, 99, 20, 30)
print("hello", end=" ")
print("world")
a = 10
b = 20
a = b
b = 30
print(a, b)
x = 5
if x > 3:
    if x < 10:
        print("A")
    else:
        print("B")
else:
    print("C")
a = True
b = False
print(a and b or a)
