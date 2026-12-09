from pathlib import Path
import re
from itertools import product, chain


with open(Path(__file__).parent / 'input.txt') as f:
    buttons = f.read().split(" ")

def press(value, tok):
    if '->' in tok:
        a, b = tok.split('->', 1)
        return int(str(value).replace(a, b))
    elif tok.startswith('*'):
        return value * int(tok[1:])
    elif tok.startswith('/'):
        return value // int(tok[1:])
    elif tok == 'oct':
        return int(format(value, 'o'))
    elif tok == 'bksp':
        return value // 10
    elif tok.isdigit():
        return int(str(value) + tok)
    else:
        raise ValueError(f'unknown button: [{tok}]')

def day5_part1(buttons):
    seen = set()
    total = 0
    seqs = list(chain.from_iterable(product(buttons, repeat=r) for r in range(1, 4)))
    for seq in seqs:
        value=0
        for button in seq:
            for tok in re.findall(r'\[([^\]]*)\]', button):
                value = press(value, tok.strip())
        if value in seen:
            continue
        total += value
        seen.add(value)
    return seen

def day5_part2(buttons):
    seen = day5_part1(buttons)
    q = list(seen)
    while q:
        value = q.pop(len(q)-1)
        for button in buttons:
            for tok in re.findall(r'\[([^\]]*)\]', button):
                temp = value
                temp = press(value, tok.strip())
                if temp not in seen and temp < 10000:
                    seen.add(temp)
                    q.append(temp)
        
    return(sum(seen))

print(day5_part2(buttons))