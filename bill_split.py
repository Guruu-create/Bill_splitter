# 1. Get input from the user (and convert strings to numbers)
total_bill = float(input("Enter the total bill amount: "))
tip_percentage = int(input("Enter tip percentage (e.g., 15 for 15%): "))
people = int(input("How many people are splitting the bill? "))

# 2. Calculate the total tip
tip_amount = total_bill * (tip_percentage / 100)

# 3. Calculate total to pay
grand_total = total_bill + tip_amount

# 4. Calculate split per person
amount_per_person = grand_total / people

# 5. Print the result rounded to 2 decimal places using an f-string
print(f"Total Bill: ${grand_total:.2f}")
print(f"Each person owes: ${amount_per_person:.2f}")