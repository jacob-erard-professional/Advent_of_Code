from pathlib import Path

with open(Path(__file__).parent / 'input.txt') as f:
    grid = f.read().split()

def part_one(grid):
    total = 0
    for i in range(len(grid[0])):
        for j in range(len(grid)):
            for k in range(len(grid) - 1 - max(i, j)):
                if grid[i][j] + grid[i][j+k+1] + grid[i+k+1][j] + grid[i + k + 1][j+k+1]  == '####':
                    total+=1
    return total

def part_two(grid):
    # I think rotations is just another loop over this, checking the pointers by rotating points clockwise or counter clockwise. Can still brute force
    total = 0
    for i in range(len(grid[0])):
        for j in range(len(grid)):
            for k in range(len(grid) - 1 - max(i, j)):
                if grid[i][j] + grid[i][j+k+1] + grid[i+k+1][j] + grid[i + k + 1][j+k+1]  == '####':
                    total+=1
                for l in range(1,k+1):
                    # rotate clockwise and check
                    if grid[i][j+l] + grid[i+l][j+k+1] + grid[i+k+1-l][j] + grid[i+k+1][j+k+1-l] == '####':
                        total+=1
    return total
                    
print(part_two(grid))