#========================
#type int, float, complex
#========================
A=52
B=62.5
C=2+3j
print(type(A))
print(type(B))
print(type(C))
D="63"
print(type(D))
E=D*3
print(E) # because D is a string, multiplying it by 3 will concatenate the string three times, resulting in "636363".

F=2
G=4
print(complex(F,G)) # This will create a complex number with real part F and imaginary part G, resulting in (2+4j).
#========================
#Math operators
#========================
#addition
print(2+3) # 5
#subtraction
print(5-3) # 2
#multiplication
print(2*3) # 6
#division
print(6/2) # 3.0
#floor division
print(7//3) # 2
#exponentiation
print(2**3) # 8
#modulos
print(7%3) # 1

# Assignment operators
x = 5
y = 3
x += y+20  # equivalent to x = x + y
print(x)  # 28

#========================
# Rounding numbers
#========================
import math
#abs() function returns the absolute value of a number
print(abs(2-10))
#round() function rounds a number to a specified number of decimal places
price=256.64655154946131387
print(round(price))#257
print(round(price, 2))#256.65
# ceil & floor functions
print(math.floor(price))#256
print(math.ceil(price))#257
# trunc() function truncates a number to its integer part
print(math.trunc(price))#256

#========================
# Advanced math functions
#========================
# sqrt() function returns the square root of a number
print(math.sqrt(64))#8.0
# pow() function returns the value of a number raised to the power of another number
print(math.pow(5, 8))#390625.0
# log() function returns the natural logarithm of a number
print(math.log(2.8756))#1.056
#sin & cos functions
print(math.sin(0.5))#0.5235987755982989
print(math.cos(0.5))#0.8775825618903728

#========================
# Random functions
#========================
import random
print(random.random()) # returns a random float between 0.0 to 1.0
print(random.randint(2,10)) # returns a random integer between 2 and 10 (inclusive)
print(random.choice([1,2,3,4,5])) # returns a random element from the list
print(random.choice("Hello World")) # returns a random character from the string
print(random.sample(range(100), 10)) # returns a list of 10 unique random numbers from 0 to 99
print(random.uniform(1,10)) # returns a random float between 1 and 10
print(random.shuffle([1,2,3,4,5])) # shuffles the list in place and returns None
print(random.choices([1,2,3,4,5], k=3)) # returns a list of 3 random elements from the list (with replacement)
print(random.triangular(1, 10, 5)) # returns a random float between 1 and 10, with a mode of 5
print(random.seed(10)) # sets the seed for the random number generator to 10, ensuring reproducibility of random numbers


#========================
# Validation of numbers
#========================
x=7.0
print(x.is_integer()) # True, because 7.0 is an integer value
y=6.5
print(y.is_integer())

x=56.2
print(isinstance(x,int))
print(isinstance(x,float))

#========================
# python challenge
#========================
# generate a random integer between 1 and 100, and check if the result is an even number
print(random.randint(1,100))
x=random.randint(1,100)
print(x)
print(x%2)
y=random.randint(1,100)
print(y)
print(y%2)
z=random.randint(1,100)
print(z)
print(z%2)
