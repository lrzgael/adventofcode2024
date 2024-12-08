

with open("day8/data.txt", "r") as file:
    data = file.read().splitlines()
Nrows = len(data)
Ncols = len(data[0])

grid = []
for line in data:
    grid.append(list(line))

antennas = {} # create dict of all antennas localization
Nantinodes = 0  
for i in range(Nrows):
    for j in range(Ncols):
        str = data[i][j]
        if str != '.':
             Nantinodes += 1
             grid[i][j] = '#'
             if str in antennas:
                antennas[str].append([i,j])
             else:
                antennas[str]= [[i,j]]
                

              
for antenna_name, antenna_coords  in antennas.items():
     Nantenna = len(antenna_coords)
     for i in range(Nantenna):
         for j in range(i+1, Nantenna):
             
             distance = [x-y for x,y in zip(antenna_coords[i], antenna_coords[j])] # merci chatgpt
             d_abs = [abs(x) for x in distance]
             
             candidate_left = [x+y for x,y in zip(antenna_coords[i], distance)]
             while (0<=candidate_left[0]<Nrows) and (0<=candidate_left[1]<Ncols):
                 if grid[candidate_left[0]][candidate_left[1]] != '#':
                     Nantinodes += 1
                     grid[candidate_left[0]][candidate_left[1]] = '#'
                 candidate_left = [x+y for x,y in zip(candidate_left, distance)]
                 
             candidate_right = [x-y for x,y in zip(antenna_coords[j], distance)]
             while (0<=candidate_right[0]<Nrows) and (0<=candidate_right[1]<Ncols):
                 if grid[candidate_right[0]][candidate_right[1]] != '#':
                     Nantinodes += 1
                     grid[candidate_right[0]][candidate_right[1]] = '#'
                 candidate_right = [x-y for x,y in zip(candidate_right, distance)]            
                 
for line in grid:
    print(line)                 
    
print(Nantinodes)
       
                        




    
    
