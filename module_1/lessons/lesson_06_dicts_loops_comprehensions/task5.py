# AI log: asked how to improve my table prints

import os

stock = {
    "banana": 6,
    "apple": 0,
    "orange": 32,
    "pear": 15,
    "pomegranate": 5,
    "grapefruit": 29,
    "watermelon": 3
}

prices = {
    "banana": 4,
    "apple": 2,
    "orange": 1.5,
    "pear": 3,
    "pomegranate": 10,
    "grapefruit": 1.75,
    "watermelon": 7
}

os.system('cls')

# print the stock
print(f'| {"Item":<20} | {"Price":>8} | {"Quantity":>8} |')
print('-' * 46)

for item, quantity in stock.items():
    print(f'| {item:<20} | {prices[item]:>8.2f} | {quantity:>8} |')

print()

cart = {}
# ---

# process input
while True:
    product = input('Enter the product name: ').strip().lower()

    if product == 'done':
        break

    if product not in stock:
        print('Product does not exist')
        continue

    if stock[product] == 0:
        print('Product is out of stock')
        continue

    quantity_input = input('Enter the quantity: ').strip()

    if not quantity_input.isdecimal():
        print('Enter a valid quantity')
        continue

    quantity = int(quantity_input)

    if not (0 < quantity <= stock[product]):
        print('Entered quantity must be positive and within available stock')
        continue

    cart[product] = cart.get(product, 0) + quantity
    stock[product] -= quantity
# ---

# print the receipt
if cart:
    total = 0

    print()
    print('Receipt:')
    print('-' * 57)
    print(f'| {"Item":<20} | {"Price":>8} | {"Quantity":>8} | {"Cost":>8} |')
    print('-' * 57)

    for item, quantity in cart.items():
        price = prices[item]
        cost = price * quantity
        total += cost

        print(f'| {item:<20} | {price:>8.2f} | {quantity:>8} | {cost:>8.2f} |')

    print('-' * 57)
    print(f'| {"Total":<42} | {total:>8.2f} |')
else:
    print('Nothing was bought.')

out_of_stock = [
    product for product, quantity in stock.items()
    if quantity == 0
]

print()
print(f'Products currently out of stock: {out_of_stock}')
# ---