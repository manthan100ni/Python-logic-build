# Take three numbers and print the median value (neither maximum nor minimum).

a = int(input("enter a no: "))
b = int(input("enter a no: "))
c = int(input("enter a no: "))

nums = [a, b, c]
nums.sort()

print(f"The median value is: {nums[1]}")