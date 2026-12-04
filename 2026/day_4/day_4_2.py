import sys 

input = sys.argv[1]

total = 0
barcode = []

with open(input, "r") as f: 
    for line in f.readlines(): 
        barcode += line.strip()
        if not barcode: 
            continue

    n = len(barcode)
    for i in range(1, n+1): 
        valid = True
        pattern = ['?'] * n

        for j,c  in enumerate(barcode): 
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
        