with open("inputs/day2.txt", "r") as f:
    INPUT = f.read()

val = {y: x+1 for x, y in enumerate("roygbv")}
rev = {x+1: y for x, y in enumerate("roygbv")}
lst = [1, 2, 3, 4, 5, 6]


def partone(inp=INPUT):
    pos = 1
    for next in inp:
        currentchar = pos % 6
        pos += val[next]-currentchar
        if val[next] <= currentchar:
            pos += 6

    pos -= 1
    return pos


def parttwo():
    old = list(INPUT)
    new = ""
    prev = 1
    for _ in range(len(INPUT)):
        highest = lst[prev-1::-1] + lst[:prev-1:-1]
        for i in highest:
            if rev[i] in old:
                new += rev[i]
                old.remove(rev[i])
                prev = i
                break
    return partone(new)


print(partone())
print(parttwo())
