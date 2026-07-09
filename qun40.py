# Take a password string and check basic rules (length ≥ 8 and contains at least one digit).

password = input("enter your pass:")

if(len(password)>=8):
    if any(ch.isdigit() for ch in password):
        print(f"you enter a exact password formet : {password}")
    else:
        print("this method is wrong please try again..  and contains at least one digit ")
else:
    print("you pass must contain 8 character")