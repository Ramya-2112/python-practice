Name=input("Enter your name: ") # user input function is used to take input from user and store it in a variable
print("Hello",Name)
x=int(input("Enter a number: ")) # int() is used to convert the input into an integer
y=int(input("Enter another number: "))
z=x+y
print("The sum is:",z) 
# Data type of the input is string by default so we need to convert it into integer using int() function
print(type(10)) # int
print(type(10.5)) # float
print(type(3+5j)) # complex
print(type({'A':'Bird'}))# dictionary
print(type(True)) # boolean
print(type('Ramya')) # string
print(type(['Ramya','Seetha','Urmila'])) # list
print(type(('Ramya','Seetha','Urmila'))) # tuple
print(type({1,2,3,4})) # set
print(type(None)) # NoneType
print(type(2-12-2026)) # date
"""print(type(21:43:30)) # time
print(type(2-12-2026 21:43:30)) # datetime"""
# python challenge
Name=input('Enter your name: ')
print('Hello,', Name)
print(len(Name)) # len() function is used to find the length of the string
print(Name[2]) # prints the first character of the string
