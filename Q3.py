amount = float(input("Enter order amount: "))
member = input("Are you a member yes/no: ").strip().lower()

if amount < 0 or amount > 100000:
    print("Invalid order amount")
else:
    if amount >= 5000:
        rate = 15
        status = "Eligible for 15% discount"
    elif member == "yes" and amount >= 2000 and amount < 5000:
        rate = 10
        status = "Eligible for 10% discount"
    else:
        rate = 0
        status = "Not eligible for discount"
    disc = amount * rate / 100
    final = amount - disc
    print("Original amount:", amount)
    print("Discount amount:", disc)
    print("Final payable amount:", final)
    print("Eligibility status:", status)
