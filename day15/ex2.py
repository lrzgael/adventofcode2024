

class WarehouseWoes():
    
    def __init__(self, grid, instructions):
        self.grid = self.resize_grid(grid)
        self.instructions = instructions
        self.Nrows = len(self.grid)
        self.Ncols = len(self.grid[0])
        
    def resize_grid(self, grid):
        _mappings = {
            "#": "##",
            "O": "[]",
            ".": "..",
            "@": "@.",
        }
        new_grid = [list("".join(_mappings[elt] for elt in line)) for line in grid]
        return new_grid
        
    def get_robot_position(self):
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                if self.grid[i][j] == "@":
                    return (i, j)
                
    def apply_instructions(self):
        
        position = self.get_robot_position()
        self.grid[position[0]][position[1]] = '.'
        
        for instruction in self.instructions:
            if instruction == '^':
                direction = [-1, 0]
                case_direction = 'vertical'
            elif instruction == 'v':
                direction = [1, 0]
                case_direction = 'vertical'
            elif instruction == '>':
                direction = [0, 1]
                case_direction = 'horizontal'
            elif instruction == '<':
                direction = [0, -1]
                case_direction = 'horizontal'
                
            newposition =  [x + y for x, y in zip(position, direction)]
            
            if self.grid[newposition[0]][newposition[1]] == '.':
                position = newposition
                
            elif self.grid[newposition[0]][newposition[1]] == '#':
                continue
            
            elif self.grid[newposition[0]][newposition[1]] in ['[', ']'] and case_direction == 'horizontal':
                count_boxes = 1
                while self.grid[newposition[0]][newposition[1]] in ['[', ']']:
                    newposition =  [x + y for x, y in zip(newposition, direction)]
                    count_boxes += 1
                if self.grid[newposition[0]][newposition[1]] == '.': # move the boxes
                    rightposition = newposition
                    for j in range(count_boxes, 0, -1):
                        leftposition = [x - y for x, y in zip(rightposition, direction)]
                        self.grid[rightposition[0]][rightposition[1]] = self.grid[leftposition[0]][leftposition[1]]
                        rightposition = leftposition
                    position = [x + y for x, y in zip(position, direction)]
                
            elif self.grid[newposition[0]][newposition[1]] in ['[', ']'] and case_direction == 'vertical':       
                stacktmp = [] # stack of left brackets in the way
                stack = []
                if self.grid[newposition[0]][newposition[1]] == '[':
                    stack.append([newposition[0], newposition[1]])
                    stacktmp.append([newposition[0], newposition[1]])
                elif self.grid[newposition[0]][newposition[1]] == ']':
                    stack.append([newposition[0], newposition[1]-1])
                    stacktmp.append([newposition[0], newposition[1]-1])
                                            
                has_to_move = True
                while has_to_move and len(stacktmp)>0:
                    tmpposition = stacktmp.pop()
                    candidates = [[x + y for x, y in zip(tmpposition, [direction[0],k])] for k in [-1,0,1]]
                    for candidate in candidates:
                        if self.grid[candidate[0]][candidate[1]] == '[':
                            stack.append([candidate[0], candidate[1]])
                            stacktmp.append([candidate[0], candidate[1]])
                    check_obstacles = [[x + y for x, y in zip(tmpposition, [direction[0],k])] for k in [0,1]]
                    for check_obstacle in check_obstacles :
                        if self.grid[check_obstacle[0]][check_obstacle[1]] == '#':
                            has_to_move = False
                
                if has_to_move: # no obstacles detected
                    if instruction == '^':
                        stack = sorted(stack, key=lambda pair: pair[0])
                    elif instruction == 'v':
                        stack = sorted(stack, key=lambda pair: pair[0], reverse=True)
                    for elt in stack:
                        boxposition = list(elt)
                        self.grid[boxposition[0]][boxposition[1]] = '.'# clear the space
                        self.grid[boxposition[0]][boxposition[1]+1] = '.'
                        newboxposition = [x+y for x,y in zip(boxposition, direction)]
                        self.grid[newboxposition[0]][newboxposition[1]] = '['# move box
                        self.grid[newboxposition[0]][newboxposition[1]+1] = ']'
                    position = [x + y for x, y in zip(position, direction)]
                    
                    
            # print(instruction)
            # self.grid[position[0]][position[1]] = '@' 
            # self.print_grid()
            # self.grid[position[0]][position[1]] = '.' 
            
                         
        self.grid[position[0]][position[1]] = '@' 
                
    def print_grid(self):
        for line in self.grid:
            print("".join(line))
        print(" ")
        
    def get_sum_coords(self):
        count = 0
        for i in range(self.Nrows):
            for j in range(self.Ncols):
                if self.grid[i][j] == '[':
                    count += 100*i + j
        return count 
                 
              
with open("day15/data.txt", "r") as file:
    data = file.readlines()        

grid, moves = "".join(data).split("\n\n")
grid = [list(row) for row in grid.split("\n")]
instructions = list("".join(moves.split("\n")))

my_class = WarehouseWoes(grid, instructions)
my_class.print_grid()
my_class.apply_instructions()
my_class.print_grid()
print(my_class.get_sum_coords())

