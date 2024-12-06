
with open("day6/data.txt", "r") as file:
    data = file.read().splitlines()
  
Nrows, Ncols = len(data), len(data[0])

    
def patrolling(data):
     # Initialize a result position_grid'
     position_grid = [['.' for _ in range(Ncols)] for _ in range(Nrows)]
     for i in range(Nrows):
         for j in range(Ncols):
             if data[i][j] == "#":
                 position_grid[i][j] = "#"
    
     # Get initial guard position
     for i in range(Nrows):
         for j in range(Ncols):
             if data[i][j] == "^": 
                 position = [i, j]
                 position_grid[i][j] = "X"
                 break
     
     directions = [[-1,0], [0,1], [1, 0], [0, -1]]
     direction_indx = 0
     
     has_leaved = False
     N_visited_pos = 1
     
     while not has_leaved:
         direction = directions[direction_indx]
         new_pos = [position[0] + direction[0], position[1] + direction[1]]
         
         if new_pos[0] < 0 or new_pos[0] >= Nrows or new_pos[1] < 0 or new_pos[1] >= Ncols:
             has_leaved = True
             return N_visited_pos, position_grid
         elif data[new_pos[0]][new_pos[1]] == "#":
             direction_indx = (direction_indx+1) % 4
         else :
             if position_grid[new_pos[0]][new_pos[1]] != "X":
                 position_grid[new_pos[0]][new_pos[1]] = "X"
                 N_visited_pos += 1
             position = new_pos
             

N_visited_pos, position_grid = patrolling(data)  
for line in position_grid:
    print(line)

print("number of positions visited by guard:", N_visited_pos)    
     
    

                 




    
    
