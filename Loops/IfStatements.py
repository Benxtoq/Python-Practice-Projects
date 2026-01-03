# if = Do some code only IF some condition is True 
# else = Do something else 

age = int(input("Enter your age: "))

if age >= 18:
    print("You can vote!")
elif age < 0:
    print("You haven't been born yet")
else:
    print("You cannot vote yet")