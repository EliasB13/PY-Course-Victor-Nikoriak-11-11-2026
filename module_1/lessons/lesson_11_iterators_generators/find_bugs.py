# AI log: none

# prediction:
# [0, 4, 16, 36, 64]
# 16
# 30
#
# actual results:
# TypeError: 'int' object is not iterable
# The first print never printed anything because list(evens) failed.
# Execution did not reach the max() or sum() print.
# Running the original max()/sum() section by itself printed 16 and then 0.

def even_squares(numbers):
    for n in numbers:
        if n % 2 == 0:
            # Bug: return ended the function at the first match
            yield n * n


evens = even_squares(range(10))
print(list(evens))

squares = (n * n for n in range(5))
print(max(squares))

# Bug: max() consumed the generator. sum() would see no values and
# return 0, so we need to create a fresh generator for the second pass.
squares = (n * n for n in range(5))
print(sum(squares))
