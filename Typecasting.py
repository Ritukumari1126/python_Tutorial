#the conversion of one data type to another data type is known as type casting in python 
#  python supports a wide variety of functions or methods like : int(),float(),str(),ord(),hex(),oct(),tuple(),set(),list(),
#  dict(),etc for the type casting in python 

# There are two types of type casting in python :
# 1. Explicit Conversion (Explicit type casting in python )

# The conversion of one data type into another data type , done via developer intervention or manually 
# as per requirement is known as explicit type conversion
#eg. int(),float(),hex(),oct(),str()etc



# 2. Implicit Conversion (Implicit type casting in python)

# Implicit conversion python jb kud apne requirements ke hisab se conversion krta hai
# Data types inpython do not have the same level . i.e . ordering of data types is not same in python .
# some of data types have higher order and some have lower order . while performing opreations
# on variables with diff data types in python one of the variable data types will be changed to the higher data type . According to the level , one data type is converted into other by python interpreter itself (automatically) .

a = "7"
b = "4"

print(int(a) + int(b))

#Implicit conversion

c = 1.9
d = 8  # interpreter converts int to float 8.0 the operations performed

print(c + d)
