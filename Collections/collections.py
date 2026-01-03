# collections = single "variable" used to store multiple values 
# List = [] ordered and changeable/ Duplicates OK
# Set = {} unordered and immutable, but Add/Remove OK. No duplicates
# Tuple = () ordered and unchangeable. Duplicates OK. FASTER 

################################## Lists ################################################
# fruit = ["apple", "banana", "orange", "coconut"]

# print(fruit[0])  # apple
# print(fruit[-1]) # coconut
# print(fruit[0:3]) # ['apple', 'banana', 'orange']
# print(fruit[::-1]) # ['coconut', 'orange', 'banana', 'apple']

# for x in fruit:
#     print(x)

# print(len(fruit))  # 4

# print("apple" in fruit)  # True

# fruit[0] = "pineapple" # change value

# fruit.append("kiwi") # add to end

# fruit.remove("banana") # remove by value

# fruit.insert(1, "strawberry") # add at index

# fruit.sort()  # sort alphabetically

# fruit.reverse()  # reverse order

# print(fruit.index("orange"))  # get index of value

# print(fruit.count("apple"))  # count occurrences of value

# for x in fruit:
#     print(x)

# fruit.clear()  # remove all items

################################## Set ################################################
# fruit = {"apple", "banana", "orange", "coconut"}

# # Cannot access by index because unordered

# fruit.add("kiwi")  # add item
# fruit.remove("banana")  # remove item
# fruit.pop()  # removes a random item
# fruit.clear()  # removes all items

# print(fruit)  # unordered

################################## Tuple ################################################
fruit = ("apple", "banana", "orange", "coconut")

print(fruit[0])  # apple
print(fruit[-1]) # coconut
print(fruit[0:3]) # ('apple', 'banana', 'orange')

fruit.index("orange")  # get index of value
print(fruit.count("apple"))  # count occurrences of value

for x in fruit:
    print(x)


