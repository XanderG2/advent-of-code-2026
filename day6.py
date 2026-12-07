from collections import deque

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

    print("\nPotential coordinates:")

    for x in range(reference[1][0] - d1, reference[1][0] + d1 + 1):
        for y in range(reference[1][1] - d1, reference[1][1] + d1 + 1):
            if (
                abs(x - reference[1][0]) + abs(y - reference[1][1]) == d1
                and abs(x - reference[2][0]) + abs(y - reference[2][1]) == d2
                and abs(x - reference[3][0]) + abs(y - reference[3][1]) == d3
            ):
                print(f"{x},{y}")


print(partone())

parttwo()

# i need to actually do this later, i used trial and error on the 5 potential points it could be.
