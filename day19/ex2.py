from functools import lru_cache

class LinenLayout():
    
    def __init__(self, data):
        self.towels, self.designs = self.parse_data(data)

    def parse_data(self, data):
        towels = data[0].strip().split(', ')
        data.pop(0)
        data.pop(0)
        designs = []
        for line in data:
            designs.append(line.strip())
        return towels, designs
    
    @lru_cache(maxsize=None)
    def count_possible_arrangements(self, design):
        count = 0
        for towel in self.towels :
            if design == towel:
                count += 1
            elif design.startswith(towel):
                count += self.count_possible_arrangements(design[len(towel):])
        return count
    
    def solve(self):
        count = 0
        for design in self.designs:
            count += self.count_possible_arrangements(design)
        return count
            
        

        
with open("day19/data.txt", "r") as file:
    data = file.readlines()      

myclass = LinenLayout(data)
print(myclass.solve())



