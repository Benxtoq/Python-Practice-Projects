# while loop = execute some code WHILE some condition remains true

#         Name example
####################################
#name = input("Enter your name: ")

#while name == "":
#    print("You didn't enter your name!")
#    name = input("Enter your name: ")

#print(f"Hello {name}!")
####################################

#       Age example

#age = int(input("Enter you age: "))

#while age < 0 or age > 140:
#    print("That is not a valid age. Try again.")
#    age = int(input("Enter you age: "))

#print(f"You are {age} years old.")

####################################

#       number example

number = int(input("Enter a number between 1 and 10: "))

while number < 1 or number > 10:
    print("That number is out of range. Try again!")
    number = int(input("Enter another number between 1 and 10: "))

print(f"You entered {number}")


