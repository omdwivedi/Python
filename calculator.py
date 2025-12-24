print("Hello Welcome to calculator")
print("Please choose the option\nChoose 1 for Addition\nChoose 2 for Subtraction\nChoose 3 for Multiplication\nChoose 4 for Division\nChoose 5 for Average")
print("Please provide the option:1,2,3,4,5:")
user_input = int(input())

if(user_input == 1):
    #def add():
        a = int(input("Enter the first value:"))
        b = int(input("Enter the Second value:"))
        result = a+b
        print(f"Hello result is {result}")
       # return result 
elif(user_input == 2):
    #def subtract():
        a = int(input("Enter the first value:"))
        b = int(input("Enter the Second value:"))
        result = a-b
        print(f"Hello result is {result}")
       # return result 
elif(user_input == 3):
    #def multiply():
        a = int(input("Enter the first value:"))
        b = int(input("Enter the Second value:"))
        result = a*b
        print(f"Hello result is {result}")
       # return result
elif(user_input == 4):
    #def division():
        a = int(input("Enter the first value:"))
        b = int(input("Enter the Second value:"))
        result = a/b
        print(f"Hello result is {result}")
      #  return result
elif(user_input == 5):
    #def avg():
        a = int(input("Enter the first value:"))
        b = int(input("Enter the Second value:"))
        result = a+b/2
        print(f"Hello result is {result}")
     #   return result
else:
    print("Invalid Input")
