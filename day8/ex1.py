

with open("day8/data.txt", "r") as file:
    data = file.read().splitlines()
Nrows = len(data)
Ncols = len(data[0])

grid = []
for line in data:
    grid.append(list(line))

antennas = {} # create dict of all antennas localization
for i in range(Nrows):
    for j in range(Ncols):
        str = data[i][j]
        if str != '.':
            if str in antennas:
                antennas[str].append([i,j])
            else:
                antennas[str]= [[i,j]]
                

Nantinodes = 0                
for antenna_name, antenna_coords  in antennas.items():
     Nantenna = len(antenna_coords)
     for i in range(Nantenna):
         for j in range(i+1, Nantenna):
             distance = [x-y for x,y in zip(antenna_coords[i], antenna_coords[j])] # merci chatgpt
             candidate_left = [x+y for x,y in zip(antenna_coords[i], distance)]
             if (0<=candidate_left[0]<Nrows) and (0<=candidate_left[1]<Ncols) and grid[candidate_left[0]][candidate_left[1]] != '#':
                 Nantinodes += 1
                 grid[candidate_left[0]][candidate_left[1]] = '#'
             candidate_right = [x-y for x,y in zip(antenna_coords[j], distance)]
             if (0<=candidate_right[0]<Nrows) and (0<=candidate_right[1]<Ncols) and grid[candidate_right[0]][candidate_right[1]] != '#':
                 Nantinodes += 1
                 grid[candidate_right[0]][candidate_right[1]] = '#'          
    
print(Nantinodes)
       
                        




    
    
