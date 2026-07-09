# Take a 4-digit number and check if the first and last digits are equal

n = int(input("enter a number: "))

a = n//1000
b = (n//100)%10
c = (n//10)%10
d = n%10

if(a == b):
    print("first and last are equal")
else:
    print("first and last are not equal")