name = input("Please enter your name: ")
age = input("Please enter your age: ")
amount = input("Please enter your amount: ")

#clean name
name = name.strip()

#validate age
try:
    age = int(age)
except ValueError:
    print("Invalid age input.")
    exit()

#validate amount
try:
    amount = float(amount)
except ValueError:
    print("Invalid amount input.")
    exit()

#age status
if age < 18:
    age_status = "Underage"
else:
    age_status = "Adult"

#spending status
if amount >= 1000:
    amount_status = "High spending"
elif 500 <= amount < 1000:
    amount_status = "Medium spending"
else:
    amount_status = "Low spending"

#final output
print(f"User: {name} | Age status: {age_status} | Spending: {amount_status}")