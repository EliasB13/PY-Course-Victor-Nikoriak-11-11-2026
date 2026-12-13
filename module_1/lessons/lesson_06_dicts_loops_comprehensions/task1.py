# AI log: none

stock = {
    "banana": 6,
    "apple": 0,
    "orange": 32,
    "pear": 15
}

prices = {
    "banana": 4,
    "apple": 2,
    "orange": 1.5,
    "pear": 3
}

# prediction: all oranges cost 48, total should be 117
total_value = 0

for item, quantity in stock.items():
    price = prices.get(item, 0)
    total_value += quantity * price

print(total_value)