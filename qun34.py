# Take 24-hour time (hours and minutes) and print whether it is AM or PM.

hours = int(input("enter a hours(0-23): "))
minutes = int(input("enter minutes(0-59): "))

if(0<= hours <=12):
    print(f"time is in the AM: {hours}:{minutes}")
elif(12< hours <=23):
    print(f"time is in the PM: {hours}:{minutes}")