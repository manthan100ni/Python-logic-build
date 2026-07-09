# Take a character and check whether it’s uppercase, lowercase, a digit, or a special character.

jassu = input("enter a character ")

print(f"your  entered character: {jassu}")

if(len(jassu)==1):
    if(jassu.isupper()):
        print("character is upper case")
    elif(jassu.islower()):
        print("character is lower case")
    elif(jassu in "0123456789"):
        print(f"character is any digit: {jassu}")
    else:
        print("you enter an special character")

else:
    print("please enter a single character")