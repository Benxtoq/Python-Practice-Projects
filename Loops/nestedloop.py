# nested loop = a loop within another loop (outer, inner)
#               outer loop:
#                   inner loop

for x in range(3):
    for y in range(1,10):
        print(y,end="")
    print()  # for new line after inner loop completes

rows = input("How many rows? ")
columns = input("How many columns? ")
symbol = input("Enter a symbol to use: ")

for i in range(int(rows)):
    for j in range(int(columns)):
        print(symbol, end="")
    print()  # new line after inner loop

