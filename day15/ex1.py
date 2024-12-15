

class WarehouseWoes():
    
    def __init__(self, grid, instructions):
        self.grid = grid
        self.instructions = instructions
        self.Nrows = len(grid)
        self.Ncols = len(grid[0])
        
            
    def get_robot_position(self):
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                if grid[i][j] == "@":
                    return (i, j)
        
    def apply_instructions(self):
        
        position = self.get_robot_position()
        self.grid[position[0]][position[1]] = '.'
        
        for instruction in self.instructions:
            if instruction == '^':
                direction = [-1, 0]
            elif instruction == 'v':
                direction = [1, 0]
            elif instruction == '>':
                direction = [0, 1]
            elif instruction == '<':
                direction = [0, -1]
                
            newposition =  [x + y for x, y in zip(position, direction)]
            test = 1
            
            if self.grid[newposition[0]][newposition[1]] == '.':
                position = newposition
            elif self.grid[newposition[0]][newposition[1]] == '#':
                continue
            elif self.grid[newposition[0]][newposition[1]] == 'O':
                while self.grid[newposition[0]][newposition[1]] == 'O':
                    newposition =  [x + y for x, y in zip(newposition, direction)]
                if self.grid[newposition[0]][newposition[1]] == '.': # move the boxes
                    tmpposition =  [x + y for x, y in zip(position, direction)]
                    self.grid[tmpposition[0]][tmpposition[1]] = '.'
                    self.grid[newposition[0]][newposition[1]] = 'O'
                    position  =  [x + y for x, y in zip(position, direction)]
                
        self.grid[position[0]][position[1]] = '@' 
              
    def print_grid(self):
        for line in self.grid:
            print(line)
        print(" ")
        
    def get_sum_coords(self):
        count = 0
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                if self.grid[i][j] == 'O':
                    count += 100*i + j
        return count 
        
with open("day15/data.txt", "r") as file:
    data = file.readlines()        

grid, moves = "".join(data).split("\n\n")
grid = [list(row) for row in grid.split("\n")]
instructions = list("".join(moves.split("\n")))

my_class = WarehouseWoes(grid, instructions)
# my_class.print_grid()
my_class.apply_instructions()
# my_class.print_grid()
print(my_class.get_sum_coords())