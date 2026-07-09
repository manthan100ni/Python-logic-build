# Take a 3-digit number and determine if the middle digit is the largest, smallest, or neither


n = int(input("enter a number: "))

a = n//100
b = (n//10)%10     
c = n%10       

if(a != b and a!= c and b!=c):
    if(b>a and b>c):
        print("b is the greatest number")
    elif(b<a and b<c):
        print("b is smallest number")
    else:
        print("Middle digit is neither largest nor smallest")
else:
    print("number are not distinct")