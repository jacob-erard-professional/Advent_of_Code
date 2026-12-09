from pathlib import Path

with open(Path(__file__).parent / 'input.txt') as f:
    instructions = f.read().strip().splitlines()

def day4_part1(instructions):
    total = 0
    for instruction in instructions:
        for k in range(1, len(instruction)+1):
            candidate_arr = [''] * k
            valid_pattern = True
            for index, letter in enumerate(instruction):
                if letter != "?":
                    if candidate_arr[index % k] == '':
                        candidate_arr[index % k] = letter
                    elif candidate_arr[index % k] == letter:
                        continue
                    else:
                        valid_pattern = False
                        break
            if valid_pattern:
                break
            
        total += k
    return total

def day4_part2(instructions):
    return day4_part1(["".join(instructions)])

print('day 1:', day4_part1(instructions))

# part 2 is just the input concatenated
print('day 2:', day4_part2(instructions))
