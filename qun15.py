# Take the hour of the day (0–23) and print “Good Morning”, “Good Afternoon”, “Good Evening”, or “Good Night”.
time = int(input("enter a time : "))
print(f"your entered time: {time}")

if(time>=1 and time<=8):
    print("good morning")
elif(time>8 and time<=16):
    print("good afternoon")
elif(time>16 and time<=20):
    print("good evening")
elif(time>20 and time<24):
    print("good night")
else:
    print("invaild time")