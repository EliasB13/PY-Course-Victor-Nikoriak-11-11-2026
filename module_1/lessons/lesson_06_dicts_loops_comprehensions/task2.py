# AI log: none

first_list = [(number, number ** 2) for number in range(1, 11)]

print(first_list)

second_list = []

for number in range(1, 11):
    second_list.append((number, number ** 2))

print(second_list)

# to me both versions are equally readable, though list comprehension syntax is taking some time getting used to