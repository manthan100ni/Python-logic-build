# If the sides form a valid triangle, determine whether it is equilateral, isosceles, or scalene.

a = float(input("ENTER A NUMBER : "))
b = float(input("ENTER A NUMBER : "))
c = float(input("ENTER A NUMBER : "))

if(a+b>c and b+c>a and c+a>b):
    print("vaild triangle")
    if(a==b and b==c):
        print("equilateral triangle")
    elif(a==b or b==c or c==a):
        print("Isosceles Triangle")
    else:
        print("scalane triangle")
else:
    print("not a vaild triangle")