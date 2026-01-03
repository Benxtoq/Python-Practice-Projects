# Python calculator 

operator = input("Enter an operator (+, -, *, /): ")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))



# if user wants to add
if operator == "+":
    result = print(num1 + num2)
# if user wants to subtract 
elif operator == "-":
    result = print(num1 - num2)
# if user wants to multiply 
elif operator == "*":
    result = print(num1 * num2)
# if user wants to divide 
elif operator == "/":
    result = print(round(num1 / num2, 2))
else: 
    print("Invalid operator")