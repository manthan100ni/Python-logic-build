# Take a character and check if it is a letter, a digit, or neither.

beta = input("enter a character: ")

# if('a'<= beta <='z' or 'A'<= beta <='Z' ):
#     print("then it is character")
# elif('0'<= beta <='9'):
#     print("then it is digit")
# else:
#     print("it is neither letter or digit")

if(beta.isalpha()):
    print("it is character")
elif(beta.isdigit()):
    print("it is digit")
else:
    print("neither alphabet or character")