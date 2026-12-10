import sys 

path = sys.argv[1]

def parse(data):
    path = []
    with open(data, "r") as f:
        for line in f: 
            if line == "": break
            path.append(line)

    return path

print(parse(path))
