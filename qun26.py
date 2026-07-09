# Take coordinates (x, y) and determine which quadrant the point lies in

x = int(input("enter a x coordinate points: "))
y = int(input("enter a y coordinate points: "))

if(x>0 and y>0):
    print("points are in 1st quadrand")
elif(x<0 and y>0):
    print("points are in 2nd quadrand")
elif(x<0 and y<0):
    print("points are in 3rd quadrand")
elif(x>0 and y<0):
    print("points are in 4th quadrand")
elif(x==0 and y==0):
    print("points are origin points")
elif(x==0):
    print("points are in y axis")
elif(y==0):
    print("points are in x axis")