# Check whether a given integer is single-digit, double-digit, or multi-digit.

n = int(input("enter a number: "))

if(n<=9):
    print("number is single digit ")
elif(n>9 and n<99):
    print("number is double digit")
else:
    print("number is multi digit")