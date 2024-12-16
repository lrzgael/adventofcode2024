import copy

class ReindeerMaze():
    
    def __init__(self, data):
        self.grid = [list(line) for line in data]
        self.Nrows = len(data)
        self.Ncols = len(data[0])
        
    def print_grid(self):
        for line in self.grid:
            print("".join(line))
        print("")
    
    def get_starting_position(self):
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                if self.grid[i][j] == 'S':
                    return [i,j]
                
    def move(self, path, direction):
        
        newpath = copy.deepcopy(path)
        
        curr_position = newpath['coords'][-1]
        
        
        if direction == newpath['directions'][-1]: # moving forward
            newpath['score'] += 1
            next_position = [x+y for x,y in zip(curr_position, direction)]
            newpath['coords'].append(next_position)
        else :
            newpath['score'] += 1000
            next_position = curr_position
            newpath['coords'].append(next_position)

        newpath['directions'].append(direction)
        
        return(newpath)
        
    def print_path(self, path):
        grid2plot = copy.deepcopy(self.grid)
        positions = path['coords']
        directions = path['directions']
        dir2plot = {'[-1, 0]': '^','[1, 0]': 'v', '[0, 1]': '>', '[0, -1]': '<',}
        
        for i in range(len(positions)):
            position = positions[i]
            grid2plot[position[0]][position[1]] = dir2plot[str(directions[i])]
            
        for line in grid2plot:
            print("".join(line))
        print("")
        
    def find_ending_paths(self):
        
        path = {}
        path['coords'] = [self.get_starting_position()]
        path['directions'] = [[0,1]]
        path['score'] = 0;
        paths = [path]
        ending_paths = []
        
        visited = {}
        
        directions = [[-1,0], [1,0], [0,1], [0,-1]]
        
        iter = 0
        while paths:
            
            path = paths.pop(0)
            curr_position = path['coords'][-1]
            curr_direction = path['directions'][-1]
            
            if self.grid[curr_position[0]][curr_position[1]] == 'E':
                    ending_paths.append(path)
                    continue
            
            if (str(curr_position), str(curr_direction)) in visited and visited[(str(curr_position), str(curr_direction))] < path['score']:
                    continue
            
            visited[(str(curr_position), str(curr_direction))] = path['score']
                     
            for direction in directions:
                new_position = [x+y for x,y in zip(curr_position, direction)]
                if self.grid[new_position[0]][new_position[1]] != '#' and new_position not in path['coords']:          
                    newpath = self.move(path, direction)
                    paths.append(newpath)


            iter+=1
            if iter%10000 == 0:
                print(iter)
            
        print(iter)
        return ending_paths
            
    def solve(self):
        ending_paths = self.find_ending_paths()
        
        best_score = 1000000000
        for path in ending_paths:
            if path['score'] < best_score:
                best_score = path['score']
        
        best_paths = []
        for path in ending_paths:
            if path['score'] == best_score:
                best_paths.append(path)
        
        tiles = set()
        for path in best_paths:
            for i in range(len(path['coords'])):
                position = path['coords'][i]
                tiles.add(str(position))
                
        return(len(tiles))
        
            
        
        
        
with open("day16/sample.txt", "r") as file:
    data = file.read() .split("\n")       

my_class = ReindeerMaze(data)
my_class.print_grid()

print(my_class.solve())
