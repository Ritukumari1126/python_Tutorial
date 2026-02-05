#A function is a block of code that performs a specific task whenever it is called. In bigger programs, where we have large amounts of code, it is advisable to create or use existing functions that make the program flow organized and neat.

# There are two types of functions:

# Built-in functions
# User-defined functions
# Built-in functions:
# These functions are defined and pre-coded in python. Some examples of built-in functions are as follows:

# min(), max(), len(), sum(), type(), range(), dict(), list(), tuple(), set(), print(), etc.

# User-defined functions:
# We can create functions to perform specific tasks as per our needs. Such functions are called user-defined functions.


def sumOfTwoNo(a,b):
    print("sum of two numbers",a+b)

sumOfTwoNo(7,4)


def calculatemean(a,b):
    mean = (a*b)/(a+b)
    print(mean)

calculatemean(7,11)


def isGreater(a,b):
    if(a>b):
        print("a is greater than b")
    else:
        print("b is greater than a")


isGreater(44,100)


def isSmaller(a,b):
    pass