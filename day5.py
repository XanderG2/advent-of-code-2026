from itertools import chain, product

with open("inputs/day5.txt", "r") as f:
    BUTTONS = [x[1:-1] for x in f.read().split()]

nums = set()

possible_buttons = chain.from_iterable(
    product(BUTTONS, repeat=i) for i in range(1, 4)
)

for combo in possible_buttons:
    number = 0
    for button in combo:
        if button.isdigit():
            number = int(str(number)+button)
        elif button[0] == "*":
            number *= int(button[1])
        elif button[0] == "/":
            number //= int(button[1])
        elif button[1:3] == "->":
            number = int(str(number).replace(button[0], button[3]))
        elif button == "oct":
            number = int(oct(number)[2:])
        elif button == "bksp":
            number = int(str(number)[:-1] or "0")
        else:
            print("UNKNOWN BUTTON??", button)
    nums.add(number)

print(sum(nums))
