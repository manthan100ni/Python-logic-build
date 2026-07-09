# Take marks (0–100) and print the corresponding grade (A/B/C/D/F).

marks = int(input("enter your marks: "))
print(f"your marks is :{marks}")

if(marks<=100 and marks>90):
    print("you get a A grade")
elif(marks<=90 and marks>80):
    print("you get a B grade")
elif(marks<=80 and marks>70):
    print("you get a C grade")
elif(marks<=70 and marks>60):
    print("you get a D grade")
elif(marks<=60 and marks>0):
    print("you get a F grade")