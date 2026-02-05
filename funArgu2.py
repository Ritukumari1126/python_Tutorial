def average(*numbers):   # when we take input arg as tuple
    print(type(numbers))
    sum = 0
    for i in numbers:
        sum = sum + i
    #print("Avg is : ",sum/len(numbers))
    return sum/len(numbers)

c = average(4,6)  


# when we take arg as dict

def name(**name):
    print("Hello",name["fname"],name["mname"],name["surname"])

name(fname = "Mrs",mname = "Ritu" , surname = "poddar")


