# Shopping cart program

foods = []
prices = []
total = 0

while True:
    food = input("What food would you like to buy (q to quit)? ")
    if food.lower() == 'q':
        break
    else:
        price = float(input(f"Enter the price of {food}: $"))
        foods.append(food)
        prices.append(price)

print("\n--- Shopping Cart ---")

for food in foods:
    print(food)

for price in prices:
    total = total + price

print(f"Your total is ${total}")