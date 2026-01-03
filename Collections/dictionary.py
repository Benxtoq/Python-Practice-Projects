# dictionary = a collection of {key;value} pairs
#              ordered and changeable. No duplicates

capitals = {"USA": "Washington, D.C.",
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}


# print(capitals["India"])  # access value by key (New Delhi)

# print(capitals.get("USA"))  # access value by key (Washington, D.C.)

# if capitals.get("Japan"):
#     print("That capital exists")
# else:
#     print("No such capital exists")

# capitals.update({"Germany": "Berlin"})  # add new key-value pair
# capitals.update({"USA": "O block"})  # update value for key
# capitals.pop("China")  # remove key-value pair
#capitals.clear()  # remove all key-value pairs

#print(capitals)

# keys = capitals.keys()  # get all keys
# print(keys)

# values = capitals.values()  # get all values
# for value in values:
#     print(value)

items = capitals.items()  # get all key-value pairs
for key, value in items:
    print(f"{key} : {value}")