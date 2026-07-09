# Take a weekday number (1–7) and determine if it is a weekday or weekend

n = int(input("enter a day: "))

day = ["MONDAY", "TUESEDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]

if(n>=1 and n<=5):
    print(f"the day is weakday: {day[n-1]}")
elif(n==6 or n==7 ):
    print(f"the  day is weakend: {day[n-1]}")
else:
    print("please enter a number between 1-7")


# by another method
'''day= int(input("Enter number (1-7)"))

if(1 <= day <= 5):
    print("Weekday")

elif(day==6 or day == 7):
    print("Weekend")

else:
    print("Invalid day number")'''