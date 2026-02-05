# Function Arguments and return statement

# There are four types of arguments that we can provide in a function:

# Default Arguments
# Keyword Arguments
# Variable length Arguments
# Required Arguments


# 1. Default arguments:
# We can provide a default value while creating a function. This way the function assumes a default value even if a value is not provided in the function call for that argument.


def name(fname,mname = "Ritu",surname="poddar"):
    print("Hello",fname,mname,surname)

name("Mrs","Abhi")  # interpreter ignores by default argument Ritu

def avgNum(a=10,b=4):
    avg = (a+b)/2
    print(avg)

avgNum(b=0)   #if we gave arguments then interpreter ignores default arguments



# 2. keyword Arguments

# We can provide arguments with key = value, this way the interpreter recognizes the arguments by the parameter name. Hence, the the order in which the arguments are passed does not matter.

def name(fname, mname, lname):
    print("Hello,", fname, mname, lname)

name(mname = "Peter", lname = "Wesker", fname = "Jade")


# 3. Required arguments:
# In case we don’t pass the arguments with a key = value syntax, then it is necessary to pass the arguments in the correct positional order and the number of arguments passed should match with actual function definition.

def name(fname, mname, lname):
    print("Hello,", fname, mname, lname)

name("Peter", "Ego", "Quill")


#4.Variable-length arguments:
# Sometimes we may need to pass more arguments than those defined in the actual function. This can be done using variable-length arguments.

# There are two ways to achieve this:

# 1.Arbitrary Arguments:

# While creating a function, pass a * before the parameter name while defining the function. The function accesses the arguments by processing them in the form of tuple.

def name(*name):
    print("Hello!!",name[0],name[1],name[2])

name("Mrs","Ritu","Poddar")
name("Abhi","Ajay","kiyansh")

def name2(*name2):
    for i in name2:
        print("Hello",i)

name2("Ajay","kiyansh","gita","bhai","riya","jijaji","abhi")


# loop in fun

def mul(a):
    for i in range(1,11):
        print("table of a",a,"*",i,"=",a*i)
    print("Table terminatedd....")

def table():
    for i in range(1,5):
        mul(i)

table()


# 2.Keyword Arbitrary Arguments:

# While creating a function, pass a * before the parameter name while defining the function. The function accesses the arguments by processing them in the form of dictionary.

def name(**name):
    print("Hello,", name["fname"], name["mname"], name["lname"])

name(mname = "Buchanan", lname = "Barnes", fname = "James")

# return Statement

# The return statement is used to return the value of the expression back to the calling function.

def name(fname, mname, lname):
    return "Hello, " + fname + " " + mname + " " + lname

print(name("James", "Buchanan", "Barnes"))

