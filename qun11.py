# Take three sides and check if they form a valid triangle

a = float(input("ENTER A NUMBER : "))
b = float(input("ENTER A NUMBER : "))
c = float(input("ENTER A NUMBER : "))

if(a+b>c and b+c>a and c+a>b):
    print("vaild triangle")
else:
    print("not a vaild triangle")