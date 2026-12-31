# AI log: none

def with_index(iterable, start=0):
    index = start

    for item in iterable:
        yield index, item
        index += 1


print(with_index("abc", 1)) # will print text representation of the generator object
print(list(with_index("abc", 1))) # will print the list of tuples, where key is index and value is a character

# I think the outputs differ, because generator is lazy and can't produce any result, unless it is actually enumerated,
# while list() creates a new list by iterating over values produced by generator