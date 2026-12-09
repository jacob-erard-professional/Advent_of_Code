from pathlib import Path

with open(Path(__file__).parent / 'input.txt') as f:
    lines = [x.split() for x in f.read().splitlines()]

seed = lines[0][1]
start = int(lines[1][2])
length = int(lines[2][2])

def day8_part1(seed, start, length):
    i = 1
    while len(seed) < (length + start):
        seed = seed + (seed[i-1:i+i-1])[::-1]
        i += 1
    return seed[start-1:start+length-1], seed

print(day8_part1(seed, start, length))