import re
import copy

class RAMrun():
    
    def __init__(self, data, gridsize, Nbytes):
        self.bytes = self.parse_data(data)
        self.Nbytes = Nbytes
        self.grid = self.construct_grid(gridsize, Nbytes)
        self.Nrows = gridsize
        self.Ncols = gridsize
        
    def parse_data(self, data):
        bytes = []
        for line in data:
            pattern = r"(\d+),(\d+)\n"
            matches = re.findall(pattern, line)
            for x,y in matches:
                bytes.append([int(y), int(x)])
        return bytes
    
    def construct_grid(self, gridsize, Nbytes):
        
        grid = [['.' for i in range(gridsize)] for j in range(gridsize)]
        
        for k in range(Nbytes):
            byte = self.bytes[k]
            grid[byte[0]][byte[1]] = '#'
            
        return grid
    
    def add_bytes(self):
        self.Nbytes +=1
        byte = self.bytes[self.Nbytes]
        self.grid[byte[0]][byte[1]] = '#'
    
    def print_grid(self):
        for line in self.grid:
            print("".join(line))
        print("")
            
    def is_path(self):
        size = len(self.grid)

        start = (0, 0)
        end = (size - 1, size - 1)

        paths= [(start, 0)] # current position + length of path 
        visited = set()
        while paths:
            position, length = paths.pop(0)
            if position == end:
                return True
            if position in visited:
                continue
            visited.add(position)
            x, y = position
            for dx, dy in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < size and 0 <= ny < size and self.grid[ny][nx] == ".":
                    paths.append(((nx, ny), length + 1))
        return False  # no path
    
    def solve(self):
        while self.is_path():
            self.add_bytes()
        return ",".join(map(str, self.bytes[self.Nbytes][::-1]))
        
             
        
with open("day18/data.txt", "r") as file:
    data = file.readlines()      

myclass = RAMrun(data, 71, 1024)
print(myclass.solve())




