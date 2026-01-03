# Python weight converter 

weight = float(input("Enter you weight: "))
unit = input("kilograms or pounds? (K or L): ")

if unit.upper() == "K":
    weight = weight * 2.205
    unit = "Lbs"
    print(f"Your weight is {round(weight, 1)} {unit}")
elif unit.upper() == "L":
    weight = weight / 2.205
    unit = "Kg"
    print(f"Your weight is {round(weight, 1)} {unit}")
else:
    print(f"{unit} was not a valid unit")
