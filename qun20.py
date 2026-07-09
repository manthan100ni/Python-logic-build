# Take a month number (1–12) and print the number of days in that month (ignore leap years).

n = int(input("enter a number: "))

days = ["january -31", "febuary-28", "March-31", "april-30", "may- 31", "june-30", "july-31", "september-30", "october-31", "november-30", "december-31"]

if(n>=1 and n<=12):
    print(days[n-1])
else:
    print("please enter a number between 1 to 12")



# this is by the dictionary method 

'''no = int(input("Enter your year number :"))
print(f"You entered {no}")

day ={'1':'31', '2':'28', '3':'31', '4':'30', '5':'31', '6':'30', '7':'31','8':'31', '9':'30', '10':'31', '11':'30', '12':'31'}


if(no>=1 and no<=12):
    print(f"Number of days: {day[str(no)]}")
else:
    print("Please enter a month number between 1 and 12")'''