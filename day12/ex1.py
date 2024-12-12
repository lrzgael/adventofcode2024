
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

    def fencing_one_region(self, position):
        borders = [position]
        plant = self.map[(position[0],position[1])][0]
        self.map[(position[0],position[1])][1] = 1 #already on a region
        directions = [[0,1], [0,-1], [1,0], [-1,0]]
        area = 1
        perimeter = 0
        while borders:
            border = borders.pop(0)
            for direction in directions:
                candidate = [x+y for x,y in zip(border, direction)]
                if 0<=candidate[0]<self.Nrows and 0<=candidate[1]<self.Ncols :
                    if self.map[(candidate[0],candidate[1])] == [plant, 0]:
                        area += 1
                        borders.append(candidate)
                        self.map[(candidate[0],candidate[1])][1] = 1 
                    elif self.map[(candidate[0],candidate[1])][0] != plant:
                        perimeter += 1
                else :
                    perimeter += 1
                        
        return area, perimeter
    
    def solve(self):
        price = 0
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                position = self.map[(i,j)]   
                if position[1] == 0:
                    area, perimeter = self.fencing_one_region([i,j])
                    price += area*perimeter
        return(price)             
                
myclass = FarmingSimulator(map, Nrows, Ncols)

print(myclass.solve())