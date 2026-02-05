#The break statement enables a program to skip over a part of the code. A break statement terminates the very loop it lies within.

for i in range(1,101,1):
    print(i ,end=" ")
    if(i==50):
        break
    else:
        print("Mississippi")
print("Thank you")


i = 1
while True:
    print(i)
    i = i+1
    if(i%100 == 0):
        break