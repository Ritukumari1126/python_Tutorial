import time

timestamp = time.strftime('%H:%M:%S')
print(timestamp)
timestamp1 = int(time.strftime('%H'))
print(timestamp1)
timestamp = time.strftime('%M')
print(timestamp)
timestamp = time.strftime('%S')
print(timestamp)

if(timestamp1>6 and timestamp1<12):
    print("GOOD MORNING")
elif(timestamp1>12):
    print("Good aftenoon")
else:
    print("Good night")