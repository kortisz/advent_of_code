import sys 

path = sys.argv[1]

def parse(data):
    seed = ""
    p_str = 0
    p_len = 0 
    with open(data, "r") as f:
        for line in f:
            if not line.strip(): continue
            typ, rest  = line.split(":", 1)
            typ = typ.strip()
            rest = rest.strip()
            if typ == "Seed":
                seed = rest
            elif typ == "Password start":
                p_str = int(rest)
            elif typ == "Password length":
                p_len = int(rest)
    return seed, p_str, p_len

def reverseString(s):
    res = []

    for i in range(len(s) - 1, -1, -1):
        res.append(s[i])

    return ''.join(res)

def create_str():
    seed, p_str, p_len = parse(path)

    i = 1
    while i < p_len + p_str:
        start = i - 1
        chunk = seed[start: start + i]
        seed = seed + reverseString(chunk)
        i += 1
    print(seed[p_str-1: p_str-1 +p_len])
    return seed

create_str()