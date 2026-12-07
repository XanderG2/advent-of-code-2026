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

print(all_connections)

# Connections   Possible positions
# 2	            Corner
# 3	            Edge
# 4	            Interior

corners = [x for x, y in all_connections.items() if len(y) == 2]

print(corners)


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


middle = -1
for x in all_connections:
    if len({distance(x, y, all_connections) for y in corners}) == 1:
        middle = x
        break

print(middle)
