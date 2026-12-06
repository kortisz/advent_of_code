import sys 

from dataclasses import dataclass

input = sys.argv[1]

LIMIT = 9999

@dataclass(frozen = True)
class Append: 
    a: int
    def apply(self, v: int) -> int:
        return int(str(v) + str(self.a))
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
        return int(str(v).replace(self.a, self.b) or "0")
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


def press(button, v: int) -> int:
    new = button.apply(v)
    return new if new <= LIMIT else v

def reachable(buttons):
    seen = {0}
    frontier = {0}
    while frontier:
        frontier = {press(b, v) for v in frontier for b in buttons} - seen
        seen |= frontier 
    return seen

with open(input, "r") as f: 
    tokens = f.read().split()

buttons = [parse(t.strip("[]")) for t in tokens]
result = reachable(buttons)
print(sum(result))