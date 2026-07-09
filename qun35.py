# Take income and age, and check if eligible for tax (age > 18 and income > 5 L).

age = int(input("enter a age of a person:"))
income = float(input("enter your income:"))

if(age>18 and income>500000):
    print("you are eligible for tax")
else:
    print("you are not eligible for tax")