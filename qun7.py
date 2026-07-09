# Take three numbers and print the largest.

n1 =  int(input("enter a number1: "))
print(f"YOU ENTER A NUMBER1: {n1}")

n2 =  int(input("enter a number2: "))
print(f"YOU ENTER A NUMBER2: {n2}")

n3 =  int(input("enter a number3: "))
print(f"YOU ENTER A NUMBER3n3: {n3}")

if(n1>n2 and n1>n3):
    print(f"n1 is largest number: {n1}")
elif(n2>n1 and n2>n3):
    print(f"n2 is largest number: {n2}")
elif(n3>n1 and n3 >n2):
    print(f"n3 is largest number: {n3}")

print("PROGRAM ENDED")