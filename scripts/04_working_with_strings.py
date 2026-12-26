# Working with Strings in Python
#==========================
# str() & type() functions
Name='Ramya'
print(type(Name)) # prints the data type of the variable
print(Name) # prints the value of the variable
Age=23
print(type(Age)) # prints the data type of the variable
print("My name is",Name,"and I am",Age,"years old") # prints the value of the variable along with some text
print("my age is :"+str(Age)) # str() function is used to convert the integer into string so that it can be concatenated with other strings
#==========================
# Math
#==========================
# len() & count() functions
password='Ramya@123'
print(len(password)) # prints the length of the string
print(password.count('@')) # prints the number of occurrences of '@' in the string
if len(password)<8: # checks if the length of the string is less than 8
    print("Password is too short") # prints if the condition is true
else:
    print("Password is strong") # prints if the condition is false

text=""" python is easy to learn 
python is powerful programming language
python is used for data science, machine learning, web development, automation and many more"""
print(text.count('python')) # prints the number of occurrences of 'python' in the string
#=========================
# Data transformation
#==========================
# Replace() function
price="123,564"
print(price.replace(',', '.')) # replaces the comma with a period

cost ="$1,234.56"
print(cost.replace("$","").replace(",", "")) # replaces the dollar sign with an empty string and removes the comma

phone_number="+49 (176) 123-4567"
print(phone_number.replace("+","00").replace("(","").replace(")","").replace("-","").replace(" ","")) # removes the plus sign, parentheses, hyphen, and spaces from the phone number

#Join strings
First_name="Ramya"
Last_name="Balaji"
Full_name=First_name+" "+Last_name # concatenates the first name and last name
print(Full_name) # prints the full name with a space
A="Ramya"
B="S"
C=A+"."+B
print(C)

# F -strings
name="Ramya"
age=23
is_student = True
print("My name is "+name+" and I am "+str(age)+" years old. Am I a student? "+str(is_student)) # concatenates the strings using + operator
print(f"my name is {name} , I am {age} years old. Am I a student? {is_student}") # f-strings are used to concatenate the strings using {} and f before the string

print(f"The mangoes are priced at {10*100} rupees per kg") # f-strings can also be used to perform calculations inside the string
price=63
print(f"mangoes {price:.2f} per kg") # f-strings can also be used to format the string to 2 decimal places using :.2f

# split() function
stamp="2026-12-25 19:46:25"
print(stamp.split(" ")) # splits the string into a list using space as the delimiter
date="2026-12-25"
print(date.split("-")) # splits the string into a list using hyphen as the delimiter
text="I am learning python programming language"
print(text.rsplit(" ", 2)) # splits the string into a list using space as the delimiter and returns the last 2 elements of the list

# string repeatition
print("Ramya "*5) # repeats the string 5 times
print("="*30) 

# indexing and slicing
Text= "Brownies"
print(Text[0]) # prints the first character of the string
print(Text[-1]) # prints the last character of the string
print(Text[0:4]) # prints the first 4 characters of the string
print(Text[0:-1:2]) # prints every second character of the string from the first character to the second last character

#=========================
# Cleaning
#==========================
# whitespace cleaning
# strip() function
text="  Ramya   "
print(len(text.strip())) # removes the whitespace from the beginning and end of the string
print(len(text.lstrip())) # removes the whitespace from the beginning of the string
print(len(text.rstrip())) # removes the whitespace from the end of the string
Word="***Bulldog***"
print(Word.strip("*")) # removes any character not just whitespace

#upper() & lower() functions
name="raMYa"
print(name.upper()) # converts the string to uppercase
print(name.lower()) # converts the string to lowercase

# challenge
Text="968-maria, ( D@t@ Engineeer ) ;; 27 y  "
print(Text.strip().replace("968-","name: ").replace(","," |").replace("(","role:").replace("@","a").replace(")","|").replace(";;","age:").replace("y","").lower())

#=========================
# Searching
#==========================
#startswith() & endswith() functions
Text="Ramya is a data engineer"
print(Text.startswith("Ramya")) # checks if the string starts with "Ramya"
phone_number="+91-8778719922"
print(phone_number.startswith("+91")) # checks if the string starts with "+91"

email="nrkjnfkjsmsddnkd"
print(email.endswith(".com")) # checks if the string ends with ".com"
# in operator
print("data" in Text) # checks if the string "data" is present in Text

# find()
phone_number="+91-8778719922"
print(phone_number[phone_number.find("-")+1:])
phone2="+00091-9840404690"
print(phone2[phone2.find("-")+1:])

#=========================
# validation
#==========================
# isalnum() & isalpha() & isnumeric() functions
text="Ramya123"
print(text.isalnum()) # checks if the string is alphanumeric
text2="Ramya"       
print(text2.isalpha()) # checks if the string is alphabetic
text3="123456"
print(text3.isnumeric()) # checks if the string is numeric
