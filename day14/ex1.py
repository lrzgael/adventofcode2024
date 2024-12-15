import re
 
class RestroomRedoubt():
    
    def __init__(self, content, Nrows, Ncols):
        self.robots = self.parse_data(content)
        self.Nrobots = len(self.robots) 
        self.Nrows = Nrows
        self.Ncols = Ncols

    def parse_data(self, content):
        pattern = (r"p=(\d+),(\d+) v=(-?\d+),(-?\d+)")
        matches = re.findall(pattern, content)
        robots = {}
        indx = 0
        for match in matches:
            x1, x2, v1, v2 = map(int, match)
            robots[indx] = [[x1, x2], [v1, v2]]
            indx += 1
        return robots
    
    def print_positions(self):
        grid = []
        for i in range(self.Nrows):
            grid.append([ "." for j in range(self.Ncols)])
        for key, value in self.robots.items():
            position = value[0]
            if grid[position[1]][position[0]] == '.':
                grid[position[1]][position[0]] = '1'
            else:
                val = int(grid[position[1]][position[0]]) + 1
                grid[position[1]][position[0]] = str(val)
        for line in grid:
            print(line)
            
                
        with open("day14/output.txt", "w") as file:
                for line in grid:
                    file.write("".join(line) + "\n")
                        
            
    def move_robots(self, time):
        for key, value in self.robots.items():
            position = value[0]
            velocity = value[1]
            newposition = [None, None]
            newposition[0] =  (position[0] + time*velocity[0]) % self.Ncols
            newposition[1] =  (position[1] + time*velocity[1]) % self.Nrows
            self.robots[key] = [newposition, velocity]
            
    def get_safety_factor(self):
        quadrant_top_left = [[0, self.Ncols//2], [0, self.Nrows//2]]
        quadrant_top_right = [[self.Ncols - self.Ncols//2, self.Ncols], [0, self.Nrows//2]]
        quadrant_bottom_left = [[0, self.Ncols//2], [self.Nrows -self.Nrows//2, self.Nrows]]
        quadrant_bottom_right = [[self.Ncols - self.Ncols//2, self.Ncols], [self.Nrows -self.Nrows//2, self.Nrows]]
        quadrants = [quadrant_top_left, quadrant_top_right, quadrant_bottom_left, quadrant_bottom_right]
        quadrants_count = [0,0,0,0]
        
        for key, value in self.robots.items():
            for k in range(4):
                quadrant = quadrants[k]
                position = value[0]
                if quadrant[0][0] <= position[0] < quadrant[0][1] and quadrant[1][0] <= position[1] < quadrant[1][1]:
                    quadrants_count[k] += 1
        
        return quadrants_count[0] * quadrants_count[1] * quadrants_count[2] * quadrants_count[3]
    
            
        
# with open("day14/sample.txt", "r") as file:
#     content = file.read()        
#     my_class = RestroomRedoubt(content, 7, 11)
    
with open("day14/data.txt", "r") as file:
    content = file.read()        
    my_class = RestroomRedoubt(content, 103, 101)

my_class.move_robots(100)
print(my_class.get_safety_factor()) 