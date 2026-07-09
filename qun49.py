# Take two dates (day and month) and determine which one comes first in the calendar.

m1 = int(input("enter a month: "))
d1 = int(input("enter a date: "))

m2 = int(input("enter a month: "))
d2 = int(input("enter a date: "))

if m1 < m2:
    print("First month comes first")
elif m2 < m1:
    print("Second month comes first")
else:
    if(d1<d2):
        print("first date come first")
    elif(d2<d1):
        print("second date come first")
    else:
        print("both are the same")