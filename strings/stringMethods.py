#Strings are immutable string cant  change thier exist string they make a another copy and change on it

a = "Ritu"
print(len(a))
print(a.upper())
print(a.lower())
print(a)

# rstrip fun ending exclamation marks ya koi bhi symbol ko  ko remove kr deta hai leading exclamation marks ko remove nhi krta hai

Name = "!!! !!Ritu poddar !!!!!!!!!!!!!"
print(Name.rstrip("!"))
a = "...ritu.."
print(a.rstrip("."))

# replace() method replaces all occurences of a string with another string

print(a.replace("ritu","Abhi"))

# split() method splits the given strings into at the specified instance and returns the seperated string as list items

print(Name.split(" "))
x = Name.split(" ")
print(len(x))

# capitalize() method turns only the first char of the string to to uppercase and rest other char of the string
# are turned to lowercase 

b = "poDDar"
print(b.capitalize()) 

# center() method aligns the string to the string as per the parameters giver by user

y = input("Enter your full name : ")
print(y.center(50))
len1 = len(y.center(60))
print(len1)

# count() method count the number of times the given value has occured within the given string

h = "Ritu !!!! Ritu!!!!!!!!!! Ritu"
print(h.count("Ritu"))

# endswith() method checks if the string ends with a given value . if yes then return True else retur false

str1 = "welcome to the world!!!"
print(str1.endswith("!!!"))
print(str1.endswith("!!!!"))

# we can even also check for a value in-between the string by providing start and end index position
print(str1.endswith("to",4,10))

# The strip() method removes any white spaces before and after the string

str2 = " Ritu poddar  "
print(str2)













#find() method searches for the first occurrrence of the given value and returns 
#
