# Take a 3-digit number and check if the sum of the first and last digit equals the middle digit.

num = int(input("enter a number"))

a = num//100
b = (num//10)%10
c = num%10

if(a+c==b):
    print("sum of the first and last digit equals the middle digit")
else:
    print("sum of the first and last digit not equals the middle digit")