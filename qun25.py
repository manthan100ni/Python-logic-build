# Check if a number is a multiple of 7 or ends with 7.

n = int(input("enter s number: "))

if(n%7== 0 or n%10==7):
    print("number is mulple of 7 or ends with 7")
else:
    print("number is not mulple of 7 or  not ends with 7")