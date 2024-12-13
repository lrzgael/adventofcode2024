import re

with open("day13/data.txt", "r") as file:
    content = file.read()
 
 
def parse_data(content):
    pattern = (r"Button A: X\+(\d+), Y\+(\d+)\n"
               r"Button B: X\+(\d+), Y\+(\d+)\n"
               r"Prize: X=(\d+), Y=(\d+)")
    matches = re.findall(pattern, content)

    data = []
    for match in matches:
        a1, a2, b1, b2, p1, p2 = map(int, match)
        data.append([[a1, a2], [b1, b2], [p1, p2]])
    return data

data = parse_data(content)

def solve_system(system):
    
    A = [system[0][0], system[0][1]]
    B = [system[1][0], system[1][1]]
    P = [system[2][0]+ 10000000000000, system[2][1]+ 10000000000000]
    
    y = (P[0]*A[1] - P[1]*A[0]) / (B[0]*A[1] - B[1]*A[0])
    x = (P[0] - B[0]*y) / A[0]
    
    if 0<x and 0<y and x.is_integer() and y.is_integer():
        result = [x,y]
    else:
        result = False
    
    return result

price = 0
for system in data:
    result = solve_system(system)
    print(result)
    if result:
        price += 3 * result[0] + result[1]
    
print(price)