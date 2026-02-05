x = int(input("Enter the value of x : "))

match x:
    case 0 :
        print("x is zero.")
    case 4:
        print("")
    
    case _ if x != 30:
        print(x,"is not 30")

    case _ if x==100:
        print(x,"is not 100")
    case _:
        print(x)
