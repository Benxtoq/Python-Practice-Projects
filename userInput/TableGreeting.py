# Benito Quintana 
# 6/11/2024
# Table Greeting
# This program is a madlib that generates a greeting message based on user input. It's a story that resembles how I would greet a table when I was a server at P.F. Chang's. 
# The program prompts the user to enter an adjective, a noun, another adjective, a verb, and a final adjective.
# It then uses these inputs to create a personalized greeting message.

# Get user input, for name and table head count
server_name = input("What is your name? ")
table_head_count = input("How many people are in your party? ")

if int(table_head_count) != 1:
    print(f"Welcome to P.F Chang's, my name is {server_name} and I will be taking care of you guys today")
else:
    print(f"Welcome to P.F Chang's my name is {server_name} and I will be taking care of you today")

# Ask if the guests are returning or new
if table_head_count != "1":
    returning_guest = input("Have you guys been to P.F. Chang's before? ")

    if returning_guest.lower() == "yes":
        member = input("Welcome back! It's great to see you again. Are you a member of the P.F. Chang's rewards program? ")

        if member.lower() == "yes":
            returning_member = input("That's great! Could you write down your email or phone number so you can earn points for your visit today? (yes or no) ")
            if returning_member.lower() == "yes":
                member_info = input("Great! would you like to give me your email or phone number? ")
                if member_info.lower() == "email":
                    email = input("Please enter your email: ")
                    print(f"Thank you! I'll sign you up with the email {email}.")
                elif member_info.lower() == "phone number":
                    phone_number = input("Please enter your phone number: ")
                    print(f"Thank you! I'll sign you up with the phone number {phone_number}.")
        elif member.lower() == "no":
            sign_up = print("Are you interested in our edamame or are you interested in trying our edamame? If you sign up you can order an edamame for free.")
        if sign_up.lower() == "yes":
            print("Great! I'll sign you up right now.")
        elif sign_up.lower() == "no":
            print("No problem!")
            
    elif returning_guest.lower() == "no":
        print("Welcome to P.F. Chang's! We're glad to have you here.")


# Ask if guests are ready to order or if they need more time
ready_to_order = input("Are you ready to order or do you need more time? (yes or no)")
if ready_to_order.lower() == "yes":
    food = input("Great! What were you guys interested in ordering today? ")
elif ready_to_order.lower() == "no":
    print("No problem! Take your time and let me know when you're ready to order.")