# Take an alphabet character and check if it lies between ‘a’ and ‘m’ or ‘n’ and ‘z’.

alpha = input("enter a character :").lower()
if(len(alpha) == 1):
    if('a' <= alpha <= 'm'):
        print("character is in between a to m")
    else:
        print("character is in between n to z")
else:
    print("please enter a single character")

    