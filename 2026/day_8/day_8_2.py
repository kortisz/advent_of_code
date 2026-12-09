import sys 
from math import isqrt 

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
    L = len(seed)                            
    start = p_str + 100_000_000_000_000 - 1  #convert to python-based indexing

    def locate(n):                          
        m = n - L #position from the end of the original seed
        i = (isqrt(8 * m + 1) + 1) // 2 #step that wrote position n
        return i, m - i * (i - 1) // 2 # how far into step i's chunk the postion is, starting at 0

    i_max, _ = locate(start + p_len - 1) #what step writes the last password character

    s = bytearray(seed, "ascii")
    i = 1
    while len(s) < 2 * i_max:                 
        s += s[i-1 : 2*i-1][::-1]
        i += 1

    result = []
    for n in range(start, start + p_len): #look up each char
        j, k = locate(n)
        result.append(chr(s[2*j - 2 - k]))
    print("".join(result))

create_str()