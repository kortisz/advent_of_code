import sys 

from dataclasses import dataclass

input = sys.argv[1]

@dataclass(frozen = True)
class Append: 
    a: int
    def apply(self, v: int) -> int:
        return self.a if v == 0 else int(str(v) + str(self.a))

@dataclass(frozen = True)
class Mul: 
    a: int 
    def apply(self, v: int) -> int: 
        return v * self.a

@dataclass(frozen = True)
class Div:
    a: int 
    def apply(self, v: int) -> int: 
        return v // self.a
@dataclass(frozen = True)
class Replace: 
    a: str 
    b: str 
    def apply(self, v: int) -> int: 
        return int(str(v).replace(self.a, self.b))
@dataclass(frozen = True)
class Oct:
    def apply(self, v: int) -> int:
        return int(f"{v:o}")
@dataclass(frozen = True)
class Bksp:
    def apply(self, v: int) ->int :
        return v // 10


def parse(t: str):
    if t == "oct":
        return Oct()
    if t == "bksp":
        return Bksp()
    if t.startswith("*"):
        return Mul(int(t[1:]))
    if t.startswith("/"):
        return Div(int(t[1:]))
    if "->" in t:
        a, b = t.split("->")
        return Replace(a, b)
    
    return Append(int(t))

def reachable(buttons, presses = 3):
    seen = {0}
    frontier = {0}

    for _ in range(presses):
        frontier = {b.apply(v) for v in frontier for b in buttons}
        seen |= frontier 
    return seen

with open(input, "r") as f: 
    tokens = f.read().split()

buttons = [parse(t.strip("[]")) for t in tokens]
result = reachable(buttons)
print(sum(result))