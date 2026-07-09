# Check if a given year is a leap year.

year = int(input("ENTER A YEAR: "))

print(f"YOU ENTER A YEAR: {year}")

if(year%4 == 0):
    print("LEAP YEAR")
elif(year%100 != 0):
    print("NOT A LEAP YEAR")
elif(year%400 == 0):
    print("LEAP YEAR")
else:
    print("NOT A LEAP YEAR")

print("PROGRAM ENDED")