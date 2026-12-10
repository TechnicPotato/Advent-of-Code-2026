from pathlib import Path

storage = {}
count = 0
scriptdir = Path(__file__).resolve().parent
filepath = scriptdir / "input.txt"

with open(filepath, "r") as file:
    # O(n) scanning
    for line in file:
        id = int(line.strip())
        if id not in storage:
            storage[id] = 1
        else:
            storage[id] += 1
        count += 1
    # Bucket based lookup
    buckets = [[] for i in range(count)]
    for i in storage:
        buckets[storage[i]].append(i)
    
    # Part 1
    ptr = count - 3
    factors = 0
    output = 1
    while ptr > 0 and factors < 3:
        if len(buckets[ptr]) > 0:
            for i in buckets[ptr]:
                factors += 1   
                output = output * i
        ptr -= 1
    print(output)
    
    ptr = 0
    output = 1
    factors = 0
    # Part 2
    while ptr < count and factors < 3:
        if len(buckets[ptr]) > 0:
            for i in buckets[ptr]:
                if factors < 3:
                    factors += 1   
                    output = output * i
        ptr += 1
    print(output)