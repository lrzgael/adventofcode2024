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
            
    def write_position(self):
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

    
    def find_only_alone_robots_position(self):
        have_to_iterate = True
        iter = 0
        while have_to_iterate:
            self.move_robots(1)
            test = set()
            for key, value in self.robots.items():
                test.add(str(value[0]))
            if self.Nrobots == len(test):
                have_to_iterate = False
            if iter == 10000:
                have_to_iterate = False
                print('Number max of iterations')
            iter += 1
        print('Number of iterations:', iter)
            
        
# with open("day14/sample.txt", "r") as file:
#     content = file.read()        
#     my_class = RestroomRedoubt(content, 7, 11)
    
with open("day14/data.txt", "r") as file:
    content = file.read()        
    my_class = RestroomRedoubt(content, 103, 101)

my_class.find_only_alone_robots_position()
my_class.write_position()
