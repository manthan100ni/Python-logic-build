# Take a number and print “Fizz” if divisible by 3, “Buzz” if divisible by 5, and “FizzBuzz” if divisible by both.
kaka = int(input("enter a number: "))

if(kaka%3 == 0 and kaka%5 == 0):
    print("FIZZBUZZ")
elif(kaka%5 == 0):
    print("BUZZ")
elif(kaka%3 == 0):
    print("FIZZ")
else:
    print("ENTER A VAILD NUMBER")
