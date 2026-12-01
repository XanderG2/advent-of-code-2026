from collections import Counter
from math import prod

with open("inputs/day1.txt", "r") as f:
    INPUT = f.readlines()

nums = list(map(int, INPUT))


def partone():
    return prod([x for x, _ in Counter(nums).most_common(3)])


def parttwo():
    return prod([x for x, _ in Counter(nums).most_common()[::-1][:3]])


print(partone())
print(parttwo())
