# Check if an amount can be evenly divided into 2000, 500, and 100 currency notes.

amount = int(input("Enter amount: "))

if amount % 100 == 0:
    print("Amount can be divided into ₹2000, ₹500, and ₹100 notes.")
else:
    print("Amount cannot be divided exactly.")

#if we want to know about the notes  

'''amount = int(input("Enter amount: "))

if amount % 100 == 0:
    n2000 = amount // 2000
    amount %= 2000

    n500 = amount // 500
    amount %= 500

    n100 = amount // 100

    print("₹2000 notes:", n2000)
    print("₹500 notes:", n500)
    print("₹100 notes:", n100)
else:
    print("Amount cannot be divided exactly.")'''