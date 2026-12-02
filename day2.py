with open("inputs/day2.txt", "r") as f:
    INPUT = f.read()

val = {y: x+1 for x, y in enumerate("roygbv")}

pos = 1
for next in INPUT:
    currentchar = pos % 6
    pos += val[next]-currentchar
    if val[next] <= currentchar:
        pos += 6

pos -= 1
print(pos)
