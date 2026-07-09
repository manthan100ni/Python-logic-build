#  Check whether a number is a perfect square (without using the square root function).

num = int(input("Enter a number: "))

for i in range(num + 1):
    if i * i == num:
        print("Perfect Square")
        break
else:
    print("Not a Perfect Square")

# by the for loop

"""num = int(input("Enter a number: "))

i = 0
while i * i < num:
    i += 1

if i * i == num:
    print("Perfect Square")
else:
    print("Not a Perfect Square")"""