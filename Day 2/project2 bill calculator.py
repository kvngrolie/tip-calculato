print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12, or 15?"))
people = int(input("How many people will split the bill?"))
bill_with_tip = ((tip/100)*bill) + bill
split_bill = bill_with_tip/people
Estimate = round(split_bill, 2)
print(f"Each person will pay: ${Estimate}")
