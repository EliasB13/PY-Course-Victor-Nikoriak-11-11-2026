# AI log: asked to check correctness of the solution

# The code that prints the board is no longer repeated because it has been moved into the print_board function.

# read_move can use return instead of break because return exits the entire function, including the while loop

import random

SIZE = 8
BOMBS = 10

def create_bombs(size, count=10):
    # Bombs: a set of (row, col) tuples, so one cell cannot get two bombs
    bombs = set()

    while len(bombs) < count:
        bombs.add((random.randint(0, size - 1), random.randint(0, size - 1) ))

    return bombs


def count_around(bombs, row, col):
    # How many bombs touch safe cell
    around = 0

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if (row + dr, col + dc) in bombs:
                around += 1

    return around


def create_board(size):
    # The board the player sees. Every row must be a NEW list:
    # [["."] * SIZE] * SIZE would repeat one and the same row 8 times
    return [["." for col in range(size)] for row in range(size)]


def print_board(board):
    size = len(board)

    print("   0 1 2 3 4 5 6 7")

    for row in range(size):
        line = str(row) + " "

        for cell in board[row]:
            line += " " + cell

        print(line)


def read_move(size):
    while True:
        answer = input("Row and column, for example 3 5: ").split()

        if len(answer) != 2 or not answer[0].isdecimal() or not answer[1].isdecimal():
            print(f"Type two numbers from 0 to {size - 1}")
            continue

        row, col = int(answer[0]), int(answer[1])

        if row >= size or col >= size:
            print("This cell is outside the board")
            continue

        return row, col


# Initialize the game
bombs = create_bombs(SIZE, BOMBS)
hidden = create_board(SIZE)
opened = 0

# Game loop
while opened < SIZE * SIZE - BOMBS:
    print_board(hidden)

    row, col = read_move(SIZE)

    if hidden[row][col] != ".":
        print("This cell is already open")
        continue

    if (row, col) in bombs:
        print("Boom! Game over.")
        break

    hidden[row][col] = str(count_around(bombs, row, col))
    opened += 1
else:
    print("You win!")

# Show where the bombs were
for row, col in bombs:
    hidden[row][col] = "*"

print_board(hidden)