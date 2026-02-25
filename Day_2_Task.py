# ------------Loop----------------

# For Loop---------
# fruits=["apple","banana","orange"]
# for fruit in fruits:
#     print(fruit)

# Looping over a string
# for char in "Python":
#     print(char)

# Example 3: Loop with index using enumerate()
# fruits=["apple","banana","cherry"]
# for i ,fruit in enumerate(fruits):
#     print(i,fruit)

# Example 4: Nested for loop (loop inside a loop)
# for i in range(1,4):
#     for j in range(1,4):
#         print(i,j)

# -------While Loop----------
# count=1
# while count<=5:
#     print(count)
    # count+=1   {imporant.......}
    
# num=1
# while num<=5:
#     print(num)
#     num+1

# answer="yes"
# while answer != "yes":
#     answer=input("Are you ready?")
# print("Great! Lets begin")

# Example 3: Guess the number game
# secret=4
# guess=8
# while guess != secret:
#     guess=int(input("Guess number:"))
#     if guess<secret:
#         print("Too low!")
#     elif guess>secret:
#         print("Too high!")
# print("Correct")

# break in loop----------------
# for x in "banana":
#     print(x)
#     if x=="n":
#         break
# for x in "banana":
    
#     if x=="n":
#         break
#     print(x)

# continue------------------
# for x in "banana":
    
#     if x=="n":
#         continue
#     print (x)
  
# total=0
# for i in range(1,6):
#     total=total + i
#     print(total)

# even nnumbers----------------

# for i in range(1,21):
#     if i%2==0:
#         print(i)

# square------------------------

# for i in range(1,11):
#     total= i*i
#     print (total)

# reverse---------------------------
# for i in range(10,0,-1):
#     print (i)

# print---------
# for i in range(5):
#     print("Python")

# multiplication of 7-----------------
# for i in range(1,11):
#     num=i*7
#     print (num)

# sum of even--------------------
# total=0
# for i in range(1,51):
#     if i%2==0:
#      total=total+i
#     print(total)

# # Q9: Print numbers but replace multiples of 5 with "Five"
# num=0
# for i in range(11):
#  if i%5==0:
#      print("five")
#  else:
#      print(i)

# Q10: Find factorial of a number
# n=6
# total=1
# for i in range(1,1+n):
#     total*=i
# print(total)

# Q11: Count how many numbers between 1-100 are divisible by both 3 and 7
# count=0
# for i in range(101):
#     if i%3==0 and i%7==0:
#      count+=1
# print (count)

# Q12: Find the largest number without using max()
# numbers=[23,54,2,6,59,98,56]
# largest=numbers[0]
# for num in numbers:
#     if num>largest:
#        largest=num 
# print (largest)

# : Print only numbers that are NOT divisible by 2 or 3
# for i in range(10):
#     if i%2!=0 and i%3!=0:
#         print(i)

# Q14: Calculate average of numbers 1 to N
# n=5
# total =0
# for  i in range(1,n+1):
#     total+=i
# average=total/n
# print (average)


# ------------While Loop-------------
#  Print 1 to 5 using while loop
# i=1
# while i<=5:
#     print(i)
#     i+=1
 
#  Keep asking for a number until user enters 0
# num=2
# while num !=0:
#     num=int(input("Enter a number"))
#     if num!= 0:
#         print("ypu entered:",num)  
# print("done")         
    
#  Find sum of digits of a number
# numbers=345678
# total=0
# while numbers>0:
#     digit =numbers %10
#     total +=digit
#     numbers=numbers//10
# print(total)

# Find first number divisible by 13 between 1-200
# for i in range(1,201):
#     if i % 13==0:
#         print(i)
#         break

# Print numbers 1-20 but skip 5 and 10
# for i in range(1,21):
#     if i==5 or i==10:
#         continue
#     print(i)


# ---------String------------
# text = "Programming"

# print(text[0:4])    
# print(text[4:7])    
# print(text[7:])      
# print(text[:4])      
# print(text[:])       
# print(text[::2])     
# print(text[::-1])    
# print(text[-4:])    
# print(text[1:-1])   

# text="Hello"
# text="j" + text[:1]
# print(text)
# print ("="*30)

# -Sting Methords------------------
# CASE METHORDS
# text="  Hello, Python   "
# print(text.upper())
# print(text.lower())
# print(text.capitalize())
# print(text.title())
# print(text.swapcase())

# Strip (Remove white space)-----------
# print(text.strip())
# print(text.lstrip())
# print(text.rstrip())

# Search Metords--------------
# text="Hello, Python"
# print(text.find("py"))

# print(text.find("Python"))      # 7   → returns starting index
# print(text.find("Java"))        # -1  → not found, returns -1
# print(text.index("Python"))     # 7   → same as find BUT raises error if not found
# print(text.count("l"))          # 3   → how many times 'l' appears
# print(text.count("Python"))     # 1
# print("Python" in text)         # True  → membership test
# print("Java" not in text)       # True


# # ── REPLACE ───────────────────────────────────
# print(text.replace("Python", "Java"))      # "Hello, Java World!"
# print(text.replace("l", "L"))              # replaces ALL occurrences
# print(text.replace("l", "L", 2))           # replaces only FIRST 2 occurrences


# ── SPLIT & JOIN ──────────────────────────────
# sentence = "apple,banana,cherry,mango"
# words = sentence.split(",")           # ['apple', 'banana', 'cherry', 'mango']
# print(words)

# sentence2 = "one two three four"
# words2 = sentence2.split()            # splits on whitespace by default
# print(words2)                         # ['one', 'two', 'three', 'four']

# # join — opposite of split
# print(", ".join(words))               # "apple, banana, cherry, mango"
# print(" | ".join(words))              # "apple | banana | cherry | mango"
# print("".join(["P","y","t","h","o","n"]))  # "Python"


# # ── CHECK METHODS (return True/False) ─────────
# print("hello".isalpha())    # True  — only letters
# print("hello1".isalpha())   # False — has a digit
# print("12345".isdigit())    # True  — only digits
# print("hello1".isalnum())   # True  — letters and digits
# print("  ".isspace())       # True  — only whitespace
# print("Hello".isupper())    # False
# print("HELLO".isupper())    # True
# print("hello".islower())    # True
# print("Hello World".istitle()) # True


# # ── STARTS/ENDS WITH ──────────────────────────
# print("Python".startswith("Py"))   # True
# print("Python".startswith("py"))   # False  (case sensitive!)
# print("Python".endswith("on"))     # True
# print("test.py".endswith(".py"))   # True  — great for file extensions!


# # ── ALIGNMENT ─────────────────────────────────
# print("hello".center(20))          # "       hello        "
# print("hello".center(20, "*"))     # "*******hello********"
# print("hello".ljust(20, "-"))      # "hello---------------"
# print("hello".rjust(20, "-"))      # "---------------hello"


# # ── OTHER USEFUL ONES ─────────────────────────
# print(len("Python"))               # 6 — length
# print("Python".zfill(10))  

# print vowels---------

# text="Programming is fun"
# vowels="aeiouAEIOU"
# count=0
# for char in text:
#     if char in vowels:
#         count+=1
# print(count)

# each line-------------
# for word in text.split():
#  print(word)
# text="malayalam"
# if text==text[::-1]:
#     print(f"{text} is a palindrom")
# else:
#     print(f"{text} is not palindrom")