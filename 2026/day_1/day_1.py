import sys

input = sys.argv[1]

try:
    with open(input, "r") as f:
        num = [line.strip() for line in f.readlines()]
        count = {element: num.count(element) for element in num}
        sorted_count = sorted(count, key=count.get, reverse = False)

        mul = 1
        for i in range(3): 
            mul = mul * int(sorted_count[i])
            print(mul)
except: 
    print("Error occured!")