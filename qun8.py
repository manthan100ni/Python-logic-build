# Take a temperature value and print “Cold”, “Warm”, or “Hot” using range conditions.
temp = int(input("enter a termperature: "))

print(f"you enter a :{temp}")

if(temp>=0 and temp<18):
    print(f"the temperature is cold: {temp}")
elif(temp>=18 and temp<31):
    print(f"the temprature is warm: {temp}")
elif(temp>=31 and temp<60):
    print(f"the temprature is hot: {temp}")

print("PROGRAM ENDED")