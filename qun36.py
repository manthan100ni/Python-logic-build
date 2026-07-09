#  Take two numbers and check if both are positive and their sum is less than 100

a = int(input("enter a number: "))
b = int(input("enter a number: "))
c= a+b
if(a>=0 and b>= 0):
    if(c<100):
        print("it is less then 100")
    else:
        print("please enter a small number")
else:
    print("enter a positive number")