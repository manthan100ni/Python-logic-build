# Take an integer (1–9999) and check if the sum of its digits is greater than the product of its digits.

n = int(input("enter a number(1-9999): "))

a = n//1000
b = (n//100)%10
c = (n//10)%10
d = n%10

sum = a+b+c+d
product = a*b*c*d

if(sum>product):
    print("Sum of digits is greater than product of digits")
else:
    print("Sum of digits is not greater than product of digits")