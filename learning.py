# """
# #print("Hello World")
# # import random
# # print(random.randrange(1,10))    
# #x = 1 
# #a = float(x)
# #print("output of A is" :a)
# #print("output of X is " :x)

# y = 2.8
# b = int(y)
# print("output of B is :",b)
# print("output of y is :" ,y)


# a = 2
# b = 33
# if(a>b):
#     print("a is greater than b")
# else: 
#     print("b is greater than a")

# age = 6
# if (age>18):
#     print("You are an adult")
# else :
#     print("You are not yet adult")
#     """
# #input function always read input value as a string     
# # a = input()
# # print(int(a)+int(a))
# # print(type(a))

# # enter_value = input("Enter something:")
# # print("Data Type of entered value is:",print( enter_value), type(enter_value))

# # value = input("Enter something:")
# # print(f"Enter value is :{value}/n Type of entered value is:{ type(value)}")

# # print('Enter your name ')
# # name = input()
# # print(f"Hello {name} welcome to python")

# # age = input("Enter your age :")
# # if(int(age)>18):
# #     print("You are eligible to vote ")
# # else:
# #     print("Sorry you are not eligible to vote")

# # x = input("Enter the first number:")
# # y = input("Enter the second number:")
# # print(f"Sum of entered value is {int(x)+int(y)}")

# # math = int(input("Enter the marks of math:"))
# # science = int(input("Enter the marks of science:"))
# # english = int(input("Enter the marks of english:"))
# # print(f"Marks obtained by student in Maths {math}\n Marks Obtained by student in Science {science}\n Marks Obtained by student in English {english}")
# # print(f"Sum of Marks:{math+science+english}")
# # print(f"Percentage of student:{(math+science+english)/300*100}")

# # value1, value2 = input("Enter the two  values \n Enter the second value ")
# # print(f"Entered first value is {value1} \n Entered second value is {value2}")

# # a,b, = input("Enter the values").split()
# # print (f"Entered values {a}\n Entered value{b}")

# # math, science, english =  map(int, input("Enter the marks for subjects : ").split())
# # print(f"Marks of student in Math:{math}\nMarks of student in Science:{science} \nMarks of student in English:{english}")


# #  list = list(map(int, input("Enter the values").split()))
# #  print(f"Enter values are {list}")

# # dict = {}
# # dict['Name'] = input("Enter your name :")
# # dict['Age'] = int(input("Enter your Age :"))
# # dict['Location'] = input("Enter your Location :")
# # print(f"Hello {dict}")

# # 
# import math
# x = input("Enter a number")
# y = math.sqrt(float(x))
# print(f"The square root of {x} is {y}")


# temp = 25
# if(temp>=25):
#     print("Temperature is hot ")
# else:
#     print("Temperature is Cold")

# score = int(input("Enter the marks:"))
# if(score>90):
#     print("Grade is A+")
# elif(score>70):
#     print("Grade is B+")
# elif(score>50):
#     print("Grade is C+")
# elif(score>40):
#     print("Grade is D+")
# else:
#     print("Student is failed")

# number = int(input("Enter the number:"))
# if number>10:
#     if number%2==0:
#         print("The Number is positive and even")
#     else:
#         print("The number is positive and odd")
# else:
#     if number ==0:
#         print("Number is 0 ")
#     else:
#         print("Number is negative")

# age = int(input("Enter the age:"))
# Status = "adult" if(age>16) else "Minor"
# print(Status)

# value = None
# if value:
#     print("Value is True")
# else:
#     print("Value is False ")

# year = int(input("Enter the Year:"))
# if (year%4==0 and year%100 != 0 ) or (year%400==0):
#     print("Leap Year")
# else:
#     print("Not a leap year")

# is_logged_in = True
# if  is_logged_in:
#     print("Welcome Back") 

# a , b = map(int, input("Enter the value:").split())
# print("a is greater than b") if(a>b) else print("b is greater than a")


# a , b = map(int, input("Enter the value:").split())
# bigger = a if(a>b) else b
# print(f"Bigger is {bigger}")

# user_name = input("Enter your name: ")
# display_name = user_name if user_name else "Guest"
# print(f"Welcome:{display_name}")

# age = 20
# is_student = True
# has_discount_code = True

# if (age < 18 or age > 65) and not is_student and has_discount_code:
#   print("Discount applies!")
"""Username and password login
original_username = "jack_sparrow"
original_password = "123456789"
username = input("Enter your username:")
password = input("Enter your password:")
if username == original_username and password == original_password :
  print("Login Succesful")
else:
  print("login failed")
"""

""" Driver age checking and confirmation for Driving 
age = int(input("Enter your age:"))
if (age<18):
    print("You are below age")
else:
 has_license = input("If you have license press True or False :")

 if has_license == "True":
    print("You are eligible to Drive")
 else:
    print("You need a license")
"""
""" Student passed exam 
score = int(input("Enter the scores:"))
attendance = int(input("Enter the attendance peercentage: "))
assignment_submission = input("Assignment submitted: YES or NO")
if(score>60):
    if(attendance>80):
        if(assignment_submission == "YES"):
          print("Student passed exam")
        else:
          print("Student missed assignment submission")
    else:
       print("Student passed with low attendence")
else:
  print("Never give up")
  """ 
"""
temp = int(input("Enter the temperature"))
sky = input("Please confirm if sky is Sunny//Cloudy/Rainy")

if (temp>20) and (sky == "Sunny"):
    print("Weather is good")
    if(temp>30) and (sky=="Sunny"):
        print("Weather is hot")
    else:
        print("Weather is humid")
else:
    print("Weather is bad")"""


"""username = "coder"
password  = 1234
active = "True"

user_name = input("Enter you username:")
pass_word = int(input("Enter your password"))
active = input("Account active status True or False")
if (user_name == username):
   if(pass_word == password):
      if(active == "True"):
         print("Login successful")
      else:
         print("Account is Inactive")
   else:
      print("Password Incorrect")
else:
   print("Username Incorrect")"""
"""
#4/dec/2025
#print number to 3
count = 1
while(count<4):
    print(count)
    count = count+1"""

"""x = [1,2,3]
y = x
z = [1,2,3]
print(x is y)
print(z is y)"""

"""my_list = ['apple','orange','strawberry']
#print('apple' in my_list)
print('grape' in my_list)
""" 
"""count = 1
while count <6:
    print(count)
    count += 1

count = 5
while count > 0:
    print(count)
    count -= 1
    """
"""
count = 1
while count < 5:
  print(count)
  count += 1
"""
"""count = 6 
while count > 0:
  print(count)
  count -= 1
else:
  print("While loop ended")
"""
"""
count =  5
while count>0:
    print(count)
    count +=1
"""
"""
language = 'python'
for x in language:
    print(x)
range (start stop step)
"""
"""for i in range(5):
    print(i)
"""
"""
for i in range(5,10,2):
   print(i)
else:
  print("for loop ended")"""

"""count = 5
while count>0:
    if count == 3:
        pass
    else:
        print(count)
        count -=1 
"""
"""
for i in range(5):
    if i == 3:
        break
    print(i)  """
"""
for i in range(10):
    if i == 5:
        continue 
    else:
        print(i)"""

# count = 10
# while count > 0:
#     print(count)
#     if count == 3:
#         continue
#     else:
#         print(count)
#         count -= 1 
"""
while True:
    user_input = input("Enter 'exit' to stop:")
    if user_input == 'exit':
        print("Congrats! you guessed it right")
        break
    else:
        print(f"Sorry,you entered:{user_input} ")   """
"""
i = 1
while i<6:
    print(i)
    i +=1
else:
    print("i is no longer than  6")"""
"""fruits = list()
fruits = list(map(str, input("Enter the fruits name:").split()))
for x in fruits:
    print(x)
# """
# for x in "banana":
#   print(x)
"""
name = list( map(str, input("Enter the names:")))
for i in name:
    print(name )"""
"""
for x in range(6):
    print(x)
  """

"""for x in range(6):
    print(x)
    if(x==3):
        pass
    else:
     print("Done with execution")

  for x in range(6):
    print(x)
    if(x==3):
        continue
    else:
     print("Done with execution")
     """
"""
for num in range(0,3):
    print(f"Outer loop iteration{num}")
    for num in range(1,5):
        print(num)
    print("- - -")"""

# while i<4:
#     for j in range(1,4):
#         print(j)
#     print("- - -")
"""
for num in range(1,4):
    for num in range(1,3):
        print(num)
    print("----") """

# for num in range(0,10):
#     for i in range(2,num):
#         if num%i == 0:
#             break
#     else:
#         print(num)
"""
a = int(input("Enter the number a "))
b = int(input("Enter the number b "))
for num in range(a,b):
    for i in range(2,num):
        if num%i == 0:
         break
    else:
        print(num)

   """
"""
i = 1
while i < 4:
    print(f"Hello Madhav {i}", end = " ")
    i+=1"""
#===============================================================================================================================
"""
n = 4
for i in range(1, n+1):
    print('*'*i)"""
"""
n = 4
for i in range(1, n+1):
    for j in range(1,i+1):
        print("*",end = "")
    print()    """

# for j in range(1,4):
#     print("*",end = " ")

# n = int(input("Enter the rows"))
# for i in range(1, n+1):
#     print("*"*i)
#triangle pattern
# n = int(input("Enter the count of rows:"))
# for i in range(n , 0 , -1):
#     for j in range(1,i+1):
#         print("*", end =" ")
#     print()
#inverted
# n = int(input("Enter the count of rows:"))
# for i in range(n , 0, -1):
#  print("*"*i)

"""n = 5
for i in range(1 , n + 1):
    print(' '*(n-i), end = "")
    print("*"(2*i-1))
"""
#================================================================================================================================
#Functions:
"""def msg():
    msg = input("Enter the message:")
    print(msg)
msg()
"""
"""
def add_num(a= None,b=None):
    a = int(input("Enter the number a "))
    b = int(input("Enter the number b "))
    print(a+b)

add_num()
"""

#fucntions to convert celsius to fahrenheit 
def celsius_to_fahrenheit():
 celsius = int((input("Enter the temperature in celsius:")))
 fahreheit = (9/5*celsius)+32
 print(fahreheit) 

celsius_to_fahrenheit()

"""def kuchbhi():
    pass
print("Hello")
"""
"""def funct():
    print("Hello From a function")

funct()
funct()
funct()
"""

"""entry = input("Hello, Please provide input:")
def show_input(entry):
  print(f"Provided entry is {entry}")

show_input(entry)


"""
"""
def my_funct(country):
   # country = input("please enter your country name:")
    result = print(f"Hello,{country} ")
    return result

my_funct(country ="India")"""

# my_funct("Israel")
# my_funct("Sweden")