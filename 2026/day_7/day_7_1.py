import sys

data = sys.argv[1]

def parse(data: str):
    coords = {}
    with open(data, "r") as f:
        for line in f: 
            stp_line = line.split()
            if not line: continue

            name = stp_line[0]

            if stp_line[2] == "at":
                x, y = map(int, stp_line[3].split(","))
                coords[name] = {"type": "fixed", "x": x, "y": y}
            elif stp_line[2] == "between": 
                p1 = stp_line[3]
                p2 = stp_line[5]
                coords[name] = {"type": "between", "p1": p1, "p2": p2}
            else: 
                dx, dy, = map(int, stp_line[2].split(","))
                relation = stp_line[4]
                coords[name] = {"type": "relation", "dx": dx, "dy": dy, "relation": relation}
    return coords
                
def compute(filepath):
    coords = parse(filepath)
    unresolved = set(coords.keys())

    while unresolved:
        computed = False
        for name in list(unresolved):
            point = coords[name]
            if point["type"] == "fixed": 
                computed = True
                unresolved.remove(name)
                continue

            elif point["type"] == "between":

                p1_name = point["p1"]
                p2_name = point["p2"]
                if coords[p1_name]["type"] or coords[p2_name]["type"] != "fixed": 
                    continue
                point[name] = {"type": "fixed",
                                "x": 0.5*(coords[p1_name]["x"] + coords[p2_name]["x"]), 
                                "y": 0.5*(coords[p1_name]["y"] + coords[p2_name]["y"])}
                computed = True
                unresolved.remove(name)
                            
            elif point["type"] == "relation":
                rel_name = point["relation"]
                if coords[rel_name]["type"] == "fixed":
                    coords["name"] = {"type": "fixed",
                                       "x": coords[rel_name]["x"] - point["dx"], 
                                       "y": coords[rel_name]["y"] - point["dy"]}
                unresolved.remove(name)
                computed = True
            
        if not computed: 
            print("Error")
            break

    print(coords)

compute(data)
