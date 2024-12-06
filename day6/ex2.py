
with open("day6/data.txt", "r") as file:
    data = [list(line.strip()) for line in file]
  
Nrows, Ncols = len(data), len(data[0])

    
def patrolling_with_loop_control(data):
    
     N_visited_pos = 1
     visited_entry = {}
    
     # Get initial guard position
     for i in range(Nrows):
         for j in range(Ncols):
             if data[i][j] == "^": 
                 init_position = [i, j]
                 visited_entry[tuple(init_position)] = (init_position, 0) 
                 break
     
     directions = [[-1,0], [0,1], [1, 0], [0, -1]]
     direction_indx = 0
     
     
     position = init_position.copy()
     
     
     while True:
         direction = directions[direction_indx]
         new_pos = [position[0] + direction[0], position[1] + direction[1]]
         
         if new_pos[0] < 0 or new_pos[0] >= Nrows or new_pos[1] < 0 or new_pos[1] >= Ncols:
             has_leaved = True
             return N_visited_pos, visited_entry, False
         elif data[new_pos[0]][new_pos[1]] == "#":
             direction_indx = (direction_indx+1) % 4
         else :
             if tuple(new_pos) not in visited_entry:
                 visited_entry[tuple(new_pos)] = (new_pos, direction_indx)
                 N_visited_pos += 1             
             elif visited_entry[tuple(new_pos)] == (new_pos, direction_indx): #There is a loop
                 return N_visited_pos, visited_entry, True
             position = new_pos
             

# test adding an obstacle to sample to get a loop
# data[6][3] = "#"
# N_visited_pos, visited_entry, is_loop  = patrolling_with_loop_control(data)  
# print(is_loop)    

# Count different loop options
loop_count = 0

# Get initial guard position
for i in range(Nrows):
     for j in range(Ncols):
         if data[i][j] == "^": 
             init_position = [i, j]
             break

for i in range(Nrows):
     for j in range(Ncols):
         if [i, j] != init_position:
             old_symbol = data[i][j]
             data[i][j] = "#"
             N_visited_pos, visited_entry, is_loop  = patrolling_with_loop_control(data)  
             data[i][j] = old_symbol
             if is_loop: loop_count +=1

print(loop_count)
             
     
    

                 




    
    
