
with open("day12/data.txt", "r") as file:
    data = file.read().split('\n')
 
Nrows = len(data)
Ncols = len(data[0]) 
map = {(i, j): [row[j], 0] for i, row in enumerate(data) for j in range(len(row))}

class FarmingSimulator:
    
    def __init__(self, map, Nrows, Ncols):
        self.map = map
        self.Nrows = Nrows
        self.Ncols = Ncols
        self.regions = {}

    def get_region(self, position):
        borders = [position]
        region = [position]
        plant = self.map[(position[0],position[1])][0]
        self.map[(position[0],position[1])][1] = 1 #already on a region
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        
        while borders:
            border = borders.pop(0)
            for direction in directions:
                candidate_position = [x+y for x,y in zip(border, direction)]
                if 0<=candidate_position[0]<self.Nrows and 0<=candidate_position[1]<self.Ncols and self.map[(candidate_position[0],candidate_position[1])] == [plant, 0]:
                    borders.append(candidate_position)
                    region.append(candidate_position)
                    self.map[(candidate_position[0],candidate_position[1])][1] = 1           
        return region
    
    def get_perimeter(self, region):
        perimeter = [[] for k in range(len(region))]
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        for k in range(len(region)):
            position = region[k]
            perimeter[k] = [direction for direction in directions]
            for direction in directions:
                neighbor = [x+y for x,y in zip(position, direction)]
                if 0<=neighbor[0]<self.Nrows and 0<=neighbor[1]<self.Ncols and self.map[(neighbor[0],neighbor[1])][0] == self.map[(position[0],position[1])][0]:
                    perimeter[k].remove(direction)
        return perimeter
    
    def get_Nsides(self, region, perimeter):
        
        Nsides = 0
        visited = []
        plus_and_minus = [-1, 1]
        for i in range(len(region)):
            position = region[i]
            directions = perimeter[i]
            for direction in directions:
                if [position,direction] in visited:
                    continue
                else:
                    Nsides += 1
                    visited.append([position, direction])
                    
                    if direction[0] == 0: # vertical segments
                        for k in plus_and_minus:
                            next_position = [x+y for x,y in zip(position,[k,0])]
                            has_to_search = True
                            while next_position in region and has_to_search:
                                indx = region.index(next_position)
                                if direction in perimeter[indx]:
                                    visited.append([next_position, direction])
                                    next_position = [x+y for x,y in zip(next_position,[k,0])]
                                else:
                                    has_to_search = False
                                    
                                
                                
                    if direction[1] == 0: # horizontal segments
                        for k in plus_and_minus:
                            next_position = [x+y for x,y in zip(position,[0,k])]
                            has_to_search = True
                            while next_position in region and has_to_search:
                                indx = region.index(next_position)
                                if direction in perimeter[indx] :
                                    visited.append([next_position, direction])
                                    next_position = [x+y for x,y in zip(next_position,[0,k])]
                                else:
                                    has_to_search = False
                                
        return Nsides
                            
    
    def solve(self):
        indx = 1
        price = 0
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                position = self.map[(i,j)]   
                if position[1] == 0:
                    region = self.get_region([i,j])
                    perimeter = self.get_perimeter(region)
                    Nside = self.get_Nsides(region, perimeter)
                    price += Nside * len(region)
                    print("region: ", position[0]," price is", Nside * len(region))
        return(price)            
                
myclass = FarmingSimulator(map, Nrows, Ncols)

print(myclass.solve())
