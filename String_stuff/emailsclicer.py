# Email slicer module 

email = input("Enter you email: ")


username = email[:email.index("@")]
domain = email[email.index("@") + 1:]

print(f"Your username is {username} and your domain is {domain}")