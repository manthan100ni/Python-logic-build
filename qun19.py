# Take a day number (1–7) and print the corresponding day name.

n = int(input("enter a number: "))
print(f"you enter a number: {n}")

if(n>=1 and n<=7):
    if(n==1):
        print("MONDAY")
    elif(n==2):
        print("TUESDAY")
    elif(n==3):
        print("WEDNESDAY")
    elif(n==4):
        print("THURSDAY")
    elif(n==5):
        print("FRIDAY")
    elif(n==6):
        print("SATURDAY")
    elif(n==7):
        print("SUNDAY")
else:
    print("PLEASE ENTER A NUMBER BETWEEN 1 TO 7")