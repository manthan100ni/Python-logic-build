# Take coordinates (x, y) and check if the point lies on the X-axis, Y-axis, or at the origin.

x = int(input("enter a no: "))
y = int(input("enter a no: "))

if(x==0 and y==0):
    print("points are at the origin")
elif(x==0):
    print("points are lies in y axis")
elif(y==0):
    print("points are lies in y axis")
else:
    print("enter points again")