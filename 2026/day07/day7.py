from pathlib import Path

import numpy as np


# Parse each line into {name: [values...]}, dropping filler words.
# "A is at 1,2" -> [1, 2]; "A is +1,-2 from B" -> [1, -2, 'B'];
# "A is between B and C" -> ['between', 'B', 'C'].
# Note: a repeated name overwrites its earlier line.
with open(Path(__file__).parent / 'input.txt') as f:
    instructions = {
    words[0]: [
        int(n) if "," in w else n
        for w in words[1:]
        if w not in {'is', 'at', 'from', 'and'}
        for n in w.split(",")
    ]
    for words in (line.split() for line in f)
    if words
}


def day7_part1(instruction, goal):
    return find_location(goal, instruction)

def find_location(node, instructions):
    place = instructions[node]
    if len(place) == 2:  # "at x,y": already a position
        location = (place[0], place[1])
    elif place[0] == 'between':  # midpoint of two other nodes
        location = middle(
            find_location(place[1], instructions),
            find_location(place[2], instructions),
        )
    else:  # "dx,dy from parent": parent's position plus the offset
        parent_location = find_location(place[2], instructions)
        location = (
            parent_location[0] + place[0],
            parent_location[1] + place[1],
        )
    instructions[node] = location  # cache so each node is solved once
    return location


def middle(location1, location2):
    return ((location1[0] + location2[0])/2, (location1[1] + location2[1])/2)

def day7_part2(goal):
    # Keep every line (duplicates included); each one is a linear equation.
    with open(Path(__file__).parent / 'input.txt') as f:
        lines = [line.split() for line in f if line.strip()]

    # Give every name that appears anywhere its own column in the matrix.
    names = sorted(
        {w[0] for w in lines}
        | {w[-1] for w in lines if w[2] != 'at'}        # "from B" / "and C"
        | {w[3] for w in lines if w[2] == 'between'}    # "between B"
    )
    col = {n: i for i, n in enumerate(names)}

    A = np.zeros((len(lines), len(names)))  # one row per line, one column per name
    b = np.zeros((len(lines), 2))           # right-hand sides: x and y columns
    for i, w in enumerate(lines):
        A[i, col[w[0]]] = 1
        if w[2] == 'at':  # A = (x, y)
            b[i] = list(map(int, w[3].split(',')))
        elif w[2] == 'between':  # 2M - A - B = 0
            A[i, col[w[0]]] = 2
            A[i, col[w[3]]] -= 1
            A[i, col[w[5]]] -= 1
        else:  # A - B = (dx, dy)
            A[i, col[w[4]]] -= 1
            b[i] = list(map(int, w[2].split(',')))

    # There are more unknowns than independent equations, so lstsq always
    # returns *some* answer. The goal is truly pinned down only if deleting
    # its column lowers the rank (i.e. the equations really depend on it).
    if np.linalg.matrix_rank(np.delete(A, col[goal], axis=1)) == np.linalg.matrix_rank(A):
        raise ValueError(f'{goal} is not uniquely determined')

    solution = np.linalg.lstsq(A, b, rcond=None)[0]
    return tuple(float(v) for v in solution[col[goal]].round(6))  # round off float noise


print(day7_part2("X"))
print(day7_part1(instructions, "SHOVEL"))
