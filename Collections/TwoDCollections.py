# 2-dimensional list = list of lists

# fruits = ["apple", "coconut", "banana", "orange"]
# vegetables = ["carrot", "broccoli", "spinach", "cauliflower"]
# meats = ["chicken", "beef", "pork", "lamb"]

# groceries = [fruits, vegetables, meats]

# print(groceries)
# print(groceries[0])        # first list
# print(groceries[1][2])     # third item in second list


num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7, 8, 9),
           ("*", 0, "#"))

for row in num_pad:
    for key in row:
        print(key, end=" ")
    print()  # new line after inner loop