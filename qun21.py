#  Take a 3-digit number and check if all digits are distinct.

n = int(input("enter a number: "))

hundred = n//100
tens = (n//10)%10         #first divide with 10 and then modules with 10 to get tens
once = n%10                 # gives the rminder for the once or last digits

if(hundred != tens and hundred!= once and tens!=once):
    print("numbers are distinct")
else:
    print("number are not distinct")