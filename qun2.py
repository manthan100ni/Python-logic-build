# Check if a number is even or odd.

n =  int(input("enter a number: "))

print(f"YOU ENTER A NUMBER: {n}")

if(n == 0):
    print("NUMBER IS WHOLE NUMBER")
elif(n%2 ==0):
    print("NUMBER IS EVEN")
else:
    print("NUMBER IS ODD")

print("PROGRAM IS ENDED")