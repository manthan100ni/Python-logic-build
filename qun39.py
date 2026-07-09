# Take electricity units consumed and calculate the bill as per slabs (using if-else).

'''Slab Rates
First 100 units → ₹5 per unit
Next 100 units (101–200) → ₹7 per unit
Above 200 units → ₹10 per unit'''

units = int(input("enter a unit consumed: "))

if(units<=100):
    bill = units *5
elif(units>=101 and units<=200):
    bill = (100*5)+((units-100)*7)
else:
    bill = (100*5)+(100*7)+((units-200)*10)

print(bill)

#rate wise code 

# unit= int(input("enter units consumed : "))

# # First 100 units → ₹5 per unit
# # Next 100 units (101–200) → ₹7 per unit
# # Above 200 units → ₹10 per unit

# if(unit <= 100):
#     print(f"Electricity consumed is {unit *5} ")
    
# elif(101 <= unit <= 200):
#     print(f"Electricity consumed is {unit *7} ")
# else:
#     print(f"Electricity consumed is {unit *10} ")