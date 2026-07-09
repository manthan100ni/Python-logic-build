# Take two numbers and determine whether both are even, both are odd, or one is even and one is odd.


n1 = int(input("enter a number n1 :"))
n2 = int(input("enter a number n2 :"))

if(n1%2 == 0 and n2%2 ==0):
    print("both are even")
elif(n1%2 != 0 and n2%2 !=0):
    print("both are odd")
elif(n1%2 != 0 and n2%2 ==0 or n1%2 == 0 and n2%2 !=0):
    print("one is ever and one is odd")

print("PROGRAM ENDED")