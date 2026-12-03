with open("inputs/day3.txt", "r") as f:
    INPUT = f.read()

ROWS = INPUT.splitlines()


def partone():
    """
    Thinking:
     from each tree check out only squares that could form from going right and down.
    """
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

    return squares


def parttwo():
    """
    Thinking:
     Set the top-left corner to A = (x,y)

     Define the vector to the next corner as:
     u = (dx,dy)

     Rotating that vector by 90deg gives:
     v = (-dy,dx)

     The four corners are therefore:

     A = (x,y)
     B = (x+dx,y+dy)
     C = (x-dy,y+dx)
     D = (x+dx-dy,y+dy+dx)

     As this means we're counting each thingy 4 times (4 starting points),
     simply just divide final answer by 4.
     MAKE SURE NOT TO COUNT 0x0 SQUARES !! this caught me out originally and i couldnt figure it out
    """

    squares = 0

    for rowi in range(len(ROWS)):
        row = ROWS[rowi]

        for coli in range(len(row)):
            col = row[coli]

            if col == ".":
                continue

            x = coli
            y = rowi

            for rowi2 in range(len(ROWS)):
                row2 = ROWS[rowi2]

                for coli2 in range(len(row2)):
                    col2 = row2[coli2]
                    if col2 == ".":
                        continue

                    x2 = coli2
                    y2 = rowi2

                    # DONT COUNT 0x0 SQUARES !!
                    if x2 == x and y2 == y:
                        continue

                    dx = x2-x
                    dy = y2-y

                    A = (x, y)
                    B = (x+dx, y+dy)
                    C = (x-dy, y+dx)
                    D = (x+dx-dy, y+dy+dx)
                    points = [A, B, C, D]

                    # check if the x and y coordinates are in the grid
                    if all(0 <= x < len(ROWS[0]) and 0 <= y < len(ROWS) for x, y in points):  # noqa: SIM102
                        # check all 4 points are trees
                        if all(ROWS[y][x] == "#" for x, y in points):
                            squares += 1

    return squares // 4


print(partone())
print(parttwo())
