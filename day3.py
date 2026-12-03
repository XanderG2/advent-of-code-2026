with open("inputs/day3.txt", "r") as f:
    INPUT = f.read()

# from each tree check out only squares that could form from going right and down.

ROWS = INPUT.splitlines()
MAX_SQUARE = len(ROWS[0])

squares = 0

for rowi in range(len(ROWS)):
    row = ROWS[rowi]

    for coli in range(MAX_SQUARE):
        col = row[coli]

        if col == ".":
            continue

        for i in range(1, MAX_SQUARE-coli):
            if rowi+i >= len(ROWS):
                break

            if row[coli+i] == "#" and ROWS[rowi+i][coli] == "#" and ROWS[rowi+i][coli+i] == "#":
                squares += 1

print(squares)
