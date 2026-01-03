# Variables notes 
# A variable is a container for storing data values.
# In Python, you can create a variable by assigning a value to it using the equals sign (=).
# The variable name should be descriptive and follow certain rules (e.g., it cannot start with a number, it cannot contain spaces, and it cannot be a reserved keyword).

# String - a sequence of characters enclosed in quotes
first_name = "Benito"
food = "pizza"
email = "Benitoq21@gmail.com"

print(f"Hello, {first_name}!")
print(f"Do you like {food}?")
print(f"Your email is {email}.")


# Integer - a whole number without a decimal point
age = 20
quantity = 5

print(f"You are {age} years old.")
print(f"You have {quantity} items in your cart.")

# Float - a number with a decimal point
price = 19.99
gpa = 3.2
distance = 3.5

print(f"The price is ${price}.")
print(f"Your GPA is {gpa}.")
print(f"You ran {distance} miles today.")

#Boolean - a data type that can only be True or False
is_student = True 
for_sale = True 
is_online = True 

print(f"Are you a student? {is_student}")

if is_student:
    print("You are a student.")
else:
    print("You are not a student.")

if for_sale:
    print("This item is for sale.")
else:
    print("This item is not for sale.")

if is_online:
    print("You are online")
else:
    print("You aren't online")