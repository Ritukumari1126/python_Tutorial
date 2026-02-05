# find() method searches for the first occurrence of the given value and returns 
#  index where it is present . if given value is absent from the string then return -1

str1 = "He's name is Dan . He is an honest man."

print(str1.find("is"))
print(str1.find("s"))

# index() method searches for the first occurrsence of the given value and returns the index where it is present 
# if given value is absent from the string then raise an exception

str1 = "He's name is Dan. Dan is an honest man."
print(str1.index("Dan"))


# isalnum() method is returns True only if the entire string only consists of A-Z,a-z,0-9
# if any other char or punctuations are present,then it return False

str1 = "WelcomeToTheConsole"
print(str1.isalnum())

#isalpha() method returns True only if the entire string only consits of A-Z,a-z. if any other char or punctuations or numbers (0-9) are present , then it return False

str1 = "Welcome"
print(str1.isalpha())

# islower() The islower() method returns True if all the characters in the string are lower case, else it returns False.

str1 = "hello world"
print(str1.islower())

# isPrintable() The isprintable() method returns True if all the values within the given string are printable, if not, then return False.

str1 = "We wish you a Merry Christmas"
print(str1.isprintable())

#The isspace() method returns True only and only if the string contains white spaces, else returns False.

str1 = "        "       #using Spacebar
print(str1.isspace())
str2 = "        "       #using Tab
print(str2.isspace())

#The istitile() returns True only if the first letter of each word of the string is capitalized, else it returns False.

str1 = "World Health Organization" 
print(str1.istitle())

str2 = "To kill a Mocking bird"
print(str2.istitle())

#The isupper() method returns True if all the characters in the string are upper case, else it returns False.

str1 = "WORLD HEALTH ORGANIZATION" 
print(str1.isupper())

#The endswith() method checks if the string starts with a given value. If yes then return True, else return False.

str1 = "Python is a Interpreted Language" 
print(str1.startswith("Python"))

#The swapcase() method changes the character casing of the string. Upper case are converted to lower case and lower case to upper case.

str1 = "Python is a Interpreted Language" 
print(str1.swapcase())


#The title() method capitalizes each letter of the word within the string.

str1 = "He's name is Dan. Dan is an honest man."
print(str1.title())