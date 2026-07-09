#  Check if a number is divisible by both 3 and 5.

n =  int(input("ENTER A NUMBER: "))

print(f"YOU ENTER A NUMBER: {n}")

if(n%5 == 0 and n%3 ==0):
    print("NUMBER IS DIVISIBLE BY 5 AND 3")
else:
    print("NUMBER IS NOT DIVISIBLE BY 5 AND 3")

print("PROGRAM IS ENDED")