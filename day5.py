from itertools import chain, product

with open("inputs/day5.txt", "r") as f:
    BUTTONS = [x[1:-1] for x in f.read().split()]


def partone():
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

    return sum(nums)


def parttwo():
    nums = {0}
    current = {0}  # the list of the numbers were working on rn

    while current:  # when we run out of new numbers, stop
        newnums = set()

        for number in current:
            for button in BUTTONS:  # apply every button to every new number
                newnumber = number
                if button.isdigit():
                    newnumber = int(str(newnumber)+button)
                elif button[0] == "*":
                    newnumber *= int(button[1])
                elif button[0] == "/":
                    newnumber //= int(button[1])
                elif button[1:3] == "->":
                    newnumber = int(
                        str(newnumber).replace(button[0], button[3]))
                elif button == "oct":
                    newnumber = int(oct(newnumber)[2:])
                elif button == "bksp":
                    newnumber = int(str(newnumber)[:-1] or "0")
                else:
                    print("UNKNOWN BUTTON??", button)

                if len(str(newnumber)) <= 4 and newnumber not in nums:
                    newnums.add(newnumber)

        nums.update(newnums)
        current = newnums  # change numbers were working on to the ones we discovered this rounnd

    return sum(nums)


print(partone())
print(parttwo())
