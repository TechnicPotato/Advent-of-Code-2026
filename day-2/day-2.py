from pathlib import Path

scriptdir = Path(__file__).resolve().parent
filepath = scriptdir / "input.txt"

storage = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
current_point = 0
distance = 0
with open(filepath) as file:
    for line in file:
        instruction = line.strip()
        for i in instruction:
            travel = storage[i] - current_point
            if travel <= 0:
                travel += 6
            distance += travel
            current_point = storage[i]
    print(distance)