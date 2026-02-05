x = int(input("Enter the first number"))
y = int(input("Enter the first number"))
z = (input("Enter the first number"))

match z:
    case "+":
        print("Sum of x and y",x+y)
    case "*":
        print("Mul of x and y",x*y)
    case "/":
        print("Divide of x and y",x/y)
    case _ if z=="%":
        print("Moduls of x and y",x%y)
    
    case _ if(x<y):
        print("canot performed opreations")
    case _ :
        print("NOT VALID OPERATORS")

