import sys 
from fractions import Fraction


def parse(path):
    equations = [] #storing the equations of the input
    
    with open(path) as f:
        for line in f:
            l = line.split()
            if not l:
                continue
            coeffs = {}

            def add(name, c): # write point to the left and coordinates to the write side, equations have form coeff = values
                coeffs[name] = coeffs.get(name, Fraction(0)) + c
            add(l[0], 1)

            x = y = 0

            if l[2] == "at":                 # P = (x, y)
                x, y = map(int, l[3].split(","))

            elif l[2] == "between":          # M - A/2 - B/2 = 0
                add(l[3], Fraction(-1, 2))
                add(l[5], Fraction(-1, 2))

            elif l[3] == "from":             # P - Q = (dx, dy)
                x, y = map(int, l[2].split(","))
                add(l[4], -1)
            
            equations.append((coeffs, Fraction(x), Fraction(y))) #store equations

    return equations

def subtract(row, pivot_row, factor): # row -= factor * pivot_row (sparse rows), general step of Gaussian elimination
    coeffs, x, y = row
    p_coeffs, px, py = pivot_row

    for name, c in p_coeffs.items(): #for each row in the pivot row 
        value = coeffs.get(name, 0) - factor * c
        if value:
            coeffs[name] = value
        else:
            coeffs.pop(name, None)

    return coeffs, x - factor * px, y - factor * py #symmetric for right side of equation
 
def row_reduce(equations): #decide which row gets subtracted from the other (Gaussian elimination style)
    pivots = {}          # pivot name -> fully reduced row with coefficient 1
    contradictions = 0  #count impossible rows

    for coeffs, x, y in equations:
        row = (dict(coeffs), x, y)
        for name in [n for n in row[0] if n in pivots]:  # variables that already have a pivot
            if name in row[0]:
                row = subtract(row, pivots[name], row[0][name])

        if not row[0]:                                  # no variables left
            contradictions += (row[1] != 0 or row[2] != 0)
            continue

        pivot = next(iter(row[0])) #pick remaining var as pivot
        factor = row[0][pivot]
        row = ({n: c / factor for n, c in row[0].items()}, row[1] / factor, row[2] / factor) #pivot has coeff 1

        for other, other_row in pivots.items():
            if pivot in other_row[0]:
                pivots[other] = subtract(other_row, row, other_row[0][pivot])
        pivots[pivot] = row

    return pivots, contradictions


equations = parse(sys.argv[1])
pivots, contradictions = row_reduce(equations)
names = {n for eq in equations for n in eq[0]}
solved = {n: (r[1], r[2]) for n, r in pivots.items() if len(r[0]) == 1}

if "X" in solved:
    print("X =", tuple(str(v) for v in solved["X"]))