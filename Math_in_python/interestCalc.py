# Python compound interest calculator 

principle = 0
rate = 0
time = 0

while principle <= 0:
    principle = float(input("Enter the principal amount: "))
    if principle <= 0:
        print("Principal can't be less than or equal to zero. Try again.")

while rate <= 0:
    rate = float(input("Enter the interest rate amount: "))
    if principle <= 0:
        print("Rate can't be less than or equal to zero. Try again.")

while time <= 0:
    time = float(input("Enter the time in years: "))
    if time <= 0:
        print("Time can't be less than or equal to zero. Try again.")

total = principle * pow((1 + rate /100), time)
print(f"The total amount after {time} years is: ${total:.2f}")