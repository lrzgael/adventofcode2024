import re
import copy

class RaceCondition():
    
    def __init__(self, data):
        self.grid = [list(line.strip()) for line in data]
        self.visited = {}
        self.Nrows = len(self.grid)
        self.Ncols = len(self.grid[0])
         
    def print_grid(self):
        for line in self.grid:
            print("".join(line))
        print("")
        
    def get_start(self):
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                if self.grid[i][j] == 'S':
                    return (i,j)
                
    def get_end(self):
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                if self.grid[i][j] == 'E':
                    return (i,j)
                
    def print_path(self, path):
        grid2plot = copy.deepcopy(self.grid)
        
        for elt in path:
            if grid2plot[elt[0]][elt[1]] == 'O':
                grid2plot[elt[0]][elt[1]] = 'X'
            else:
                grid2plot[elt[0]][elt[1]] = 'O'
        
        for line in grid2plot:
            print("".join(line))
        print("")
        
            
    def get_bestpath(self, start, end):

        paths= [(start, [start])] # current position + history of path 
        visited = set()
        while paths:
            position, history = paths.pop(0)
            if position == end:
                return history
            if position in visited:
                continue
            visited.add(position)
            x, y = position
            for dx, dy in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.Nrows and 0 <= ny < self.Ncols and self.grid[nx][ny] != "#":
                    paths.append(((nx, ny), history + [(nx, ny)]))
        return 'no path'
    
    def get_len_bestpath(self, start, end):

        paths= [(start, 0)] # current position + history of path 
        visited = set()
        while paths:
            position, length = paths.pop(0)
            if position in self.visited:
                return self.visited[position]
            if position == end:
                return length
            if position in visited:
                continue
            visited.add(position)
            x, y = position
            for dx, dy in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.Nrows and 0 <= ny < self.Ncols and self.grid[nx][ny] != "#":
                    paths.append(((nx, ny), length + 1))
        return 100000000000
    
    def store_path_in_visited(self, path):
        score = len(path) - 1
        for i in range(score):
            elt = path[i]
            if elt not in self.visited:
                self.visited[elt] = score - i
    
    def solve(self):
        
        # Initialisation
        start = self.get_start()
        end = self.get_end()
        bestpath = self.get_bestpath(start, end)
        score_init = len(bestpath)-1
        self.store_path_in_visited(bestpath)
        
        
        # test cheats
        count = 0
        directions = []
        for dx in range(-20, 20 + 1):
            remaining_dist = 20 - abs(dx)
            for dy in range(-remaining_dist, remaining_dist + 1):
                directions.append((dx,dy))
                
        indx = 0
        for pos, (x, y) in enumerate(bestpath):
            visited_cheats = set()
            for dir, (dx, dy) in enumerate(directions):
                nx = x + dx
                ny = y + dy
                if 0 <= nx < self.Nrows and 0 <= ny < self.Ncols and self.grid[nx][ny]!='#':
                    if (nx,ny) in visited_cheats:
                        continue
                    nscore = self.get_len_bestpath((nx,ny), end) + abs(dx) + abs(dy) + indx
                    visited_cheats.add((nx,ny))
                    if (score_init - nscore) >= 100:
                        count +=1
            indx += 1
                        
        return count 
    
                   
        
with open("day20/data.txt", "r") as file:
    data = file.readlines()   


myclass = RaceCondition(data)
# print(myclass.solve_bruteforce())
print(myclass.solve())

# start = myclass.get_start()
# end = myclass.get_end()
# myclass.print_path(myclass.get_bestpath(start, end))





