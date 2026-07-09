#  Take three numbers and check if they can form a Pythagorean triplet.

a =  int(input("enter a number: "))
b =  int(input("enter a number: "))
c =  int(input("enter a number: "))

if(a*a + b*b == c*c):
    print("pythagoren triplet")
else:
    print("not a pyhtagoren theorm")