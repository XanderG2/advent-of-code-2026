from collections import deque
from math import isqrt

with open("inputs/day6.txt", "r") as f:
    INPUT = f.read()

connections = {
    int(a.split("-")[0]): {int(z) for z in a.split("-")[1].split(",")}
    for a in INPUT.splitlines()
}

all_connections: dict[int, set[int]] = {}
for num, connection in connections.items():
    if num in all_connections:
        all_connections[num] |= connection
    else:
        all_connections[num] = connection
    for connect in connection:
        if connect in all_connections:
            all_connections[connect].add(num)
        else:
            all_connections[connect] = {num}

# Connections   Possible positions
# 2	            Corner
# 3	            Edge
# 4	            Interior

corners = [x for x, y in all_connections.items() if len(y) == 2]


def distance(x: int, y: int, graph: dict[int, set[int]]):
    """Breadth-first search"""

    visited = {x}
    queue = deque([(x, 0)])

    while queue:
        current, dist = queue.popleft()

        if current == y:
            return dist

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, dist + 1))

    return -1


def partone():
    middle = -1
    for x in all_connections:
        if len({distance(x, y, all_connections) for y in corners}) == 1:
            middle = x
            break

    return middle


def parttwo():

    width = isqrt(len(all_connections))

    reference = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    # Calculate distances from each reference light
    distances = {
        num: {
            light: distance(num, light, all_connections)
            for light in all_connections
        }
        for num in reference
    }

    d1 = distances[1][2026]
    d2 = distances[2][2026]
    d3 = distances[3][2026]

    for x in range(47 - d1, 47 + d1 + 1):
        for y in range(30 - d1, 30 + d1 + 1):
            if (
                abs(x - 47) + abs(y - 30) == d1
                and abs(x - 29) + abs(y - 59) == d2
                and abs(x - 56) + abs(y - 35) == d3
            ):
                print(x, y)


print(partone())
# print(
parttwo()  # )
# i need to actually do this later, i used trial and error on the 5 potential points it could be.
