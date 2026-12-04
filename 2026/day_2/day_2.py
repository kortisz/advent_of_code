import sys

input = sys.argv[1]

##___Task 1___##

with open(input, "r") as f: 
    dist = 0 
    squ = {'r' : 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    current = 'r'

    while 1: 
        char = f.read(1)
        if char == "":
            break
        if current == char:
            dist += 6
        else: 
            dist += (squ[char] - squ[current]) % 6

        current = char

    print(dist)

##___Task 2___##

with open(input, "r") as f: 
    dist = 0 
    squ = {'r' : 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    current = 'r'

    data = []
    while 1:
        char = f.read(1)
        if char == "":
            break

        data.append(char)

    data.sort(key = lambda x: (squ[current] - squ[x]) % 6, reverse = False)

    for i in range(len(data)):
        if current == data[i]:
            dist += 6
        else:
            dist += (squ[data[i]] - squ[current]) % 6

        current = data[i]
    print(dist)
  


      