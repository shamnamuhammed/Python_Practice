# Mutablity_---------------------
# my_list=[1,2,3]
# my_list[0]=99
# print(my_list)

# my_tuple=(1,2,3)
# my_tuple[0]=99
# print (my_tuple)

# a=[1,2,34,5,4]
# b=a
# b[0]=22
# print(a)
# print(b)


# b=a.copy()
# b[0]=22
# print(a)    
# print(b)

# --------------List----------------
# 1.Access items---------
# fruits=["apple","banana","cherry","mango","orange"]
# print(fruits[1])
# print(fruits[-1])

# slicing---------------
# print(fruits[::1])
# print(fruits[2:4:1])
# print(fruits[2:3:])
# print(fruits[3::])
# print(fruits[:3:])
# print(fruits[::])
# print(fruits[:-1:])

# Nested-List--------------
# matrix=[[1,2,3],[4,5,6],[7,8,9]]
# print(matrix[0])
# print(matrix[1][2])
# print(matrix[2][1])
# print(matrix[1])
# print(matrix[0][2])

# 2.change item----------------
# fruits=["apple","banana","cherry","mango","orange"]
# print(fruits[0])
# fruits[0]="avacado"
# print(fruits)
# fruits[1:3]=["blueberry","coconut"]
# print(fruits)

# nums=[1,2,3,4,5,6]
# nums[2:4]=[20,32,44]
# print(nums)

# add-Items
fruits=["apple", "banana", "cherry"]
# fruits.append(["mango","baanan"])
# print(fruits)

# fruits.insert(1,"blueberry")
# print(fruits)

# fruits.extend(["kiwi","papaya"])
# print(fruits)

# fruits.remove("cherry")
# print (fruits)

# removed=fruits.pop(1)
# print(removed)
# print(fruits)
# last=fruits.pop()
# print(last)
# print(fruits)

# fruits=["apple","banana","cherry"]
# loop through values directly
# for fruit in fruits:
#     print(fruit)

#  Loop with index using range + len
# for i in range(len(fruits)):
#     print(i,fruits[i])

#  enumerate 
# for i ,fruit in enumerate(fruits):
#     print(f"{i}:{fruit}")

# while loop-----------------
# i=0
# while i<len(fruits):
#     print(fruits[i])
#     i+=1

# Loop with condition----------------
# numbers=[3,4,2,7,8,9,-11,-2]
# for num in numbers:
#     if num>0:
#         print(num,"is positive")
#     else:
#         print(num,"is negative")

# Nested loop -2D list
# matrix=[[1,2,3,],[4,5,6],[7,8,9]]
# for  row in matrix:
#     for num in row:
#         print(num,end="")
#     print()

# # -----List Comprehension-----------
# # Normal way-----------------
# squares=[]
# for i in range(1,6):
#     squares.append(i**2)
# print(squares)
# # comprension--------
# squares=[i**2 for i in range(1,6)]
# print (squares)


# All even numbers 1-20
# even=0
# for i in range(1,21):
#     if i %2==0:
#         even+=i
# print(even)

# even=[i for i in range(1,21)if i %2==0]
# print("even")

# Squares of odd numbers
# odd_square=[i**2 for i in range(1,11)if i%2!=0]
# print(odd_square)

# Convert all strings to uppercase
# fruits=["apple","banane","cherry","dates"]
# upper=[f.upper()for f in fruits]
# print(upper)

# Get lengths of each word
# words=["python","is","awesome"]
# length=[len(w) for w in words]
# print (length)

# Filter words longer than 3 characters
# long_word=[w for w in words if len(w)>3]
# print(long_word)

# Nested list comprehension — flatten a 2D list
# matrix=[[1,2,3],[4,5,6],[7,8,9]]
# flat=[num for row in matrix for num in row]
# print(flat)

# ------Important List Methords-----------
nums=[3, 1, 4, 1, 5, 9, 2, 6, 5,3 ]
# print(len(nums))
# print(nums.count(3))
# # -----------Sorting--------------
# nums.sort()
# print (nums)

# nums.sort(reverse=True)
# print(nums)

# new=sorted([3,4,2,1,7])
# print(new)

# ------------Reversing-----------
# nums.reverse()
# print(nums)

# -------------Copying--------------
# copy1=nums.copy()
# copy2=nums[:]
# copy3=list(nums)
# print(copy1,copy2,copy3)

# --------Others--------------------
# print(min(nums))
# print(max(nums))
# print(sum(nums))

# ===========Tuple================
# empty=()
# single=(32,442)
# single_wrong=(23)
# coord=(1,3)

# print(type(single))
# print(type(single_wrong))

# point=3,4
# print(type(point))
# print(point)

# -----------Access Tuple---------------
# person =("Alice",25,"Engineer","Mumbai")
# # unpacking*********************
# name,age,job,city=person
# print(name)
# print(city)

# Partial unpacking using *------------
# first,*rest=(1,2,3,4,5)
# print(first)
# print(rest)

# *start,last=(5,6,7,8,9)
# print(start)
# print(last)

# Swap variables using tuple (most Pythonic way!)
# a=10
# b=20
# a,b=b,a
# print(a,b)

# Update Tupla*******************
# 1.convert into list
# point=(3,5,6)
# temp=list(point)
# temp[0]=44
# point=tuple(temp)
# print(point)

# 2.concatenate
# t1=(1,2,3)
# # t1=t1+(4,5)
# t1=(7,9)+t1
# print(t1)

# 3.Rebuild using slicing
# t=(10,20,30,40)
# t=t[:2]+(99,)+t[3:]
# print(t)

# Mutable items INSIDE a tuple CAN be changed
# data=([1,2,3,],45,6)
# data[0][2]=99
# print(data)

# Loop*********************

colors=("red","green","blue","yellow")
# 1.loop by value
# for color in colors:
#     print(color)

# 2.loop with Index
# for i ,color in enumerate(colors):
#     print(f"{i}:{color}")

# 3.loop with range
# for i in range(len(colors)):
#     print(colors[i])
    
# unpack each element
# students=[("Alice", 90), ("Bob", 85), ("Charlie", 92)]
# for name,score in students:
#     print(f"{name} scored {score}")

# important Tuple Methords......................
# Tuple has only 2 methods (because it's immutable!)

# nums=(3,4,1,5,6,7,6,9)
# print(nums.count(6))
# print(nums.count(1))
# print(nums.index(3))
# print(nums.index(6))

# buit-in functions-------------------
# print(len(nums))
# print(min(nums))
# print(max(nums))
# print(sorted(nums))
# print(sum(nums))
# print(9 in nums)
