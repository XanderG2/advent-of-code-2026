with open("inputs/day7.txt", "r") as f:
    INSTRUCTIONS = f.readlines()

locations = {x.split()[0]: " ".join(x.split()[1:]) for x in INSTRUCTIONS}


def evaluate(instruction, locations: dict[str, str]):
    if instruction in locations:
        instruction = locations[instruction]
    newInstruction = instruction.split()
    if newInstruction[:2] == ["is", "between"]:
        for i in range(len(newInstruction)):
            j = newInstruction[i]
            if j in locations:
                newInstruction[i] = evaluate(j, locations)
        pos1 = [int(x) for x in newInstruction[2].split(",")]
        pos2 = [int(x) for x in newInstruction[4].split(",")]
        return f"{(pos1[0]+pos2[0])//2},{(pos1[1]+pos2[1])//2}"
    elif newInstruction[:2] == ["is", "at"]:
        return newInstruction[2]
    elif newInstruction[0] == "is":
        pos = evaluate(newInstruction[-1], locations).split(",")
        return f"{int(pos[0]) + int(newInstruction[1].split(",")[0])},{int(pos[1]) + int(newInstruction[1].split(",")[1])}"


print(evaluate(locations["SHOVEL"], locations))
