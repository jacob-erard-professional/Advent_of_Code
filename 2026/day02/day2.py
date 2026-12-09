from pathlib import Path
from collections import Counter
from itertools import permutations

with open(Path(__file__).parent / 'input.txt') as f:
    instructions = f.read().strip()


def get_distance(instructions):
    characters = ['r', 'o', 'y', 'g', 'b', 'v']
    position = 1
    for char in instructions:
        while char != characters[position % 6]:
            position += 1
        position += 1
    return position - 1


def maximize_distance(instructions):
    word_counts = Counter(instructions)
    best = 0
    for path in permutations(word_counts):
        program = ''.join(color * word_counts[color] for color in path)
        best = max(best, get_distance(program))
    return best


print('Part 1:', get_distance(instructions))
print('Part 2:', maximize_distance(instructions))
