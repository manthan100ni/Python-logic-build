# Take day and month and check if it forms a valid calendar date (ignoring leap years)
months = int(input("enter a month: "))
day = int(input("enter a days: "))

if(months<=1 and months>=12):
    print("vailed month")
elif(months==2):
    if(day>=1 and day<=28):
        print("vaild days")
    else:
        print("invaild days")
elif(months in [4,6,9,11]):
    if(day>=1 and day<=30):
        print("vaild days")
    else:
        print("invaild days")
else:
    if(day>=1 and day<=31):
        print("vaild days")
    else:
        print("invaild days")
