# AI log: none

# I decided to use create_board() function from a minesweeper game from L8
# The original implementation is still important for updating board state after a player turn
# The generator can be helpful if we want to draw the board lazily or preview the first few rows

import sys


def create_board(size):
    # Every row must be a NEW list.
    return [["." for col in range(size)] for row in range(size)]


def generate_board_rows(size):
    for row in range(size):
        yield ["." for col in range(size)]


rows_printed = 0
for row in generate_board_rows(12):
    print(" ".join(row))
    rows_printed += 1
    if rows_printed == 10:
        break

size = 1000
board = create_board(size)
rows = generate_board_rows(size)

# measured with size = 1000:
# outer board list: 8856 bytes. Fresh generator object: 232 bytes.
print(f"List: {sys.getsizeof(board)} bytes")
print(f"Generator: {sys.getsizeof(rows)} bytes")
