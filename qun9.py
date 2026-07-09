# Take a character and check if it’s a vowel or consonant.

char = input("ENTER A CHARACTER: ").lower()

print(f"YOU ENTER A CHARACTER: {char}")

if(char in "aeiou"):
    print("YOU ENTER A VOWEL")
else:
    print("YOU ENTER AN CONSONANT ")