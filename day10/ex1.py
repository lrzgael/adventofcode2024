
with open("day10/data.txt", "r") as file:
    lines = file.readlines()
    map = [[int(digit) for digit in line.strip()] for line in lines if line.strip()]


def get_trailhead_score(row_th, col_th,  map):
    directions = [[0,1], [0,-1], [1,0], [-1,0]]
    trail = [[row_th, col_th]]
    trail_endpoint = []
    Nrows = len(map)
    Ncols = len(map[0])
    
    while trail:
        curr_pos = trail.pop(0)
        for direction in directions:
            new_pos = [x+y for x,y in zip(curr_pos, direction)]
            if 0<= new_pos[0] < Nrows and 0<= new_pos[1] < Ncols and map[new_pos[0]][new_pos[1]] == map[curr_pos[0]][curr_pos[1]] + 1:
                if map[new_pos[0]][new_pos[1]] == 9 and new_pos not in trail_endpoint:
                    trail_endpoint.append(new_pos)
                else:
                    trail.append(new_pos)
    return(len(trail_endpoint))

 
sum_score = 0                   
for i in range(len(map)):
    for j in range(len(map[0])):
        if map[i][j] == 0:
            sum_score += get_trailhead_score(i, j,map)
            
print(sum_score)