principle = 0
rate = 0
time = 0

while True :
    principle = float(input("Enter the principle amount: "))
    if principle < 0:
        print("principle amount must be greater than 0. please try again.")
    else:
        break
    
while True :
    rate = float(input("Enter the interest rate: "))
    if rate < 0:
        print("interest rate must be greater than 0. please try again")
    else:
        break
    
while True :
    time = float(input("Enter the time in years: "))
    if time < 0:
        print("Insert a valid time. please try again.")
    else:
        break
    
total = principle * ((1 + rate / 100) ** time)
print(f"Balance after {time} year/s: ₹{total:.2f}")