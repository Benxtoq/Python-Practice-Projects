# Indexing = accessing elements of a sequence using [] (indexing operators)
#            [start : end : step] # start is inclusive, end is exclusive

credit_number = "1234-5678-9012-3456"

#print(credit_number[0])
#print(credit_number[0:4])  # Accesses the first four characters of the string
#print(credit_number[5:9])  # Accesses the characters from index 5 to 8 (inclusive of 5, exclusive of 9)
#print(credit_number[5:])   # Accesses the characters from index 5 to the end of the string
#print(credit_number[-1:])  # Accesses the last character of the string
#print(credit_number[::2])   # Accesses every second character starting from the first character

# Get last 4 digits of the credit card number
#last_digits = credit_number[-4:]
#print(f"XXXX-XXXX-XXXX-{last_digits}")

credit_number = credit_number[::-1]  # Reverses the string
print(credit_number)