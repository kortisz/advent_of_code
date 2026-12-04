import sys

input = sys.argv[1]

tree = '#'
with open(input, "r") as f: 

    grid = [line.strip() for line in f.readlines() if line.strip()]

    len_rows = len(grid)
    len_col = len(grid[0])

    trees = {(r,c) for r in range(len_rows) for c in range(len_col) if grid[r][c] == tree}

    squares = set()
    tree_list = list(trees) 

    for i in range(len(tree_list)):
        r1, c1 = tree_list[i]
        for j in range(len(tree_list)):
            if i == j: continue

            r2, c2 = tree_list[j]
            
            # distance between corner 1 and corner 2
            dr = r2-r1 
            dc = c2-c1

            r3 = r2-dc
            c3 = c2+dr
            r4 = r1-dc
            c4 = c1+dr

            if (r3, c3) in trees and (r4, c4) in trees: 
                sq = tuple(sorted([(r1, c1), (r2, c2), (r3, c3), (r4, c4)]))
                squares.add(sq)

print(len(squares))