# Check if one of two given numbers is a multiple of the other.

a = int(input("enter a number: "))
b = int(input("enter a number: "))

if(a%b == 0 or b%a ==0):
    print("one is multiple of another")
else:
    print("not multiple of each other")