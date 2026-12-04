import sys 

input = sys.argv[1]

total = 0

with open(input, "r") as f: 
    for line in f.readlines():
        n = len(line.strip())
        for i in range(1, n+1): 
            valid = True
            pattern = ['?'] * n

            for j in range(n): 
                c = line[j]
                if c == '?':
                    continue

                s = j % i
                if pattern[s] == '?':
                    pattern[s] = c
                elif pattern[s] != c:
                    valid = False
                    break
            if valid: 
                total += i 
                break
print(total)
        