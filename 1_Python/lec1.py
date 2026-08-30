# import sys
# print(sys.version)

# Indentation

# if 5>2:
#     print('five is greater than two!')

# Variables

# x=5
# y=7
# print(x)
# print(y)

# Print Text

# print("Hello World!")
# print("I am learning Python.")
# print("It is awesome!")

# print("Hello World!", end=" ")
# print("I will print on the same line.")

# Print Numbers

# print(3)
# print(358)
# print(50000)

# print(3 + 3)
# print(2 * 5)

# print("I am", 35, "years old.")

# Python Comments

# print("Hello, World!") #This is a comment

# Variables
# x = 5
# y = "John"
# print(x)
# print(y)

# Casting
# x = str(3)    # x will be '3'
# y = int(3)    # y will be 3
# z = float(3)  # z will be 3.0

# x, y, z = "Orange", "Banana", "Cherry"
# print(x)
# print(y)
# print(z)

# Global Variables
# x = "awesome"
# def myfunc():
#     print("Python is " + x)
# myfunc()

# x = "awesome"
# def myfunc():
#     global x
#     x = "fantastic"
#     print("Python is " + x)
# myfunc()
# print("Python is " + x)

# def myfunc():
#     global x
#     x = "fantastic"
# myfunc()
# print("Python is " + x)

# Data Types
# Text Type:	str
# Numeric Types:	int, float, complex
# Sequence Types:	list, tuple, range
# Mapping Type:	dict
# Set Types:	set, frozenset
# Boolean Type:	bool
# Binary Types:	bytes, bytearray, memoryview
# None Type:	NoneType

# Random Number
# import random
# print(random.randrange(1, 10))
# print(random.randrange(1, 100))

# import random
# fruits = ["apple", "banana", "mango", "orange"]
# print(random.choice(fruits))

# Casting
# x = int(1)   # x will be 1
# y = int(2.8) # y will be 2
# z = int("3") # z will be 3

# x = float(1)     # x will be 1.0
# y = float(2.8)   # y will be 2.8
# z = float("3")   # z will be 3.0
# w = float("4.2") # w will be 4.2

# x = str("s1") # x will be 's1'
# y = str(2)    # y will be '2'
# z = str(3.0)  # z will be '3.0'

# Strings
# print("Hello")
# print('Hello')
# print("It's alright")
# print("He is called 'Johnny'")
# print('He is called "Johnny"')

# a = """Lorem ipsum dolor sit amet, consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua."""
# print(a)

# for x in 'banana':
#     print(x)

# x="Python is awesome"
# print(len(x))

# txt = "The best things in life are free!"
# print('free' in txt)
# if 'free' in txt:
    # print('Yes, "free" is present.')
# print("expensive" not in txt)

# Slicing
# x = "Muhammad"
# print(x[0:4])

# Upper Case
# a = "Hello, World!"
# print(a.upper())

# # Lower Case
# print(a.lower())

# # Remove Whitespace
# a = " Hello, World! "
# print(a.strip()) # returns "Hello, World!"

# # Replace String
# a = "Hello, World!"
# print(a.replace("H", "J"))

# Split String
# a = "Hello, World!"
# print(a.split(",")) # returns ['Hello', ' World!']

# String Concatenation
# a = "Hello"
# b = "World"
# c = a + b
# print(c)

a = "Hello"
b = "World"
c = a + " " + b
print(c)