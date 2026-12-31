# AI log: none

def in_range(start, end, step=1):
    current = start

    if step > 0:
        while current < end:
            yield current
            current += step
    else:
        while current > end:
            yield current
            current += step


descending = list(in_range(10, 0, -3)) # will return an array of generated values [10, 7, 4, 1]
empty = list(in_range(5, 1)) # will return []
print(descending)
print(empty)

# comparing to built-in range
assert descending == list(range(10, 0, -3))
assert empty == list(range(5, 1))
