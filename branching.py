kw_hours = int(input("Enter the KW hours used: "))

# Calculate the amount owed
if kw_hours <= 1000:
    amount_owed = kw_hours * 0.07633
else:
    amount_owed = (1000 * 0.07633) + ((kw_hours - 1000) * 0.09259)

print("Amount owed is $" + str(amount_owed))