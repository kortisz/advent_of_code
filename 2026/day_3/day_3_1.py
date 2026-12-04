import sys

input = sys.argv[1]

tree = '#'
with open(input, "r") as f: 

    grid = [line.strip() for line in f.readlines() if line.strip()]

    len_rows = len(grid)
    len_col = len(grid[0])

    cnt = 0

    for r in range(len_rows):
        for c in range(len_col):
            if grid[r][c] == tree:
                max_s = min(len_rows-r, len_col-c)
                for s in range(1, max_s):
                    if (grid[r][c+s] == tree and 
                        grid[r+s][c] == tree and 
                        grid[r+s][c+s] == tree):
                        cnt += 1

    print(cnt)