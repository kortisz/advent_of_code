import sys 

path = sys.argv[1]

def parse(data):
    final_coords = {} #stores all final coordinates
    ref_coords = {} #stores coords which are in the middle of two other coords
    relative_coords = {} #stores coords which need to be computed relative to an other

    with open(data, "r") as f:
        for line in f:
            stripped_line = line.split()
            if not stripped_line: continue #error handling

            name = stripped_line[0]

            if stripped_line[2] == "at":
                x, y = map(int, stripped_line[3].split(","))
                final_coords[name] = (x,y)

            elif stripped_line[2] == "between":
                ref_coords[name] = (stripped_line[3], stripped_line[5])

            elif stripped_line[3] == "from":
                dx, dy = map(int, stripped_line[2].split(","))
                relative_coords[name] = (dx, dy, stripped_line[4])

    return final_coords, ref_coords, relative_coords

def sort_data():
    sorted_path = sorted(parse(path), key = str.casefold)
    return sorted_path

print(sort_data())

def resolve():
    final_coords, ref_coords, relative_coords = parse(path)

    progress = True
    while progress:
        progress = False

        for name, (ref_1, ref_2) in ref_coords.items():
            if name not in final_coords and ref_1 in final_coords and ref_2 in final_coords:
                x1, y1 = final_coords[ref_1]
                x2, y2 = final_coords[ref_2]

                final_coords[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
                progress = True

        for name, (dx, dy, rel) in relative_coords.items():
            if name not in final_coords and rel in final_coords:
                x, y = final_coords[rel]
                final_coords[name] = (x + dx, y + dy)
                progress = True

    return final_coords, ref_coords, relative_coords