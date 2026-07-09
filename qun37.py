# Take a single digit (0–9) and print its word form (“Zero” to “Nine”).

a = int(input("enter a number: "))
b =  ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


if(a>=0 and a<=9):
    print(b[a])
else:
    print("you enter invaild number")
