import re
import copy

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
    
    def is_possible(self, design):
        for towel in self.towels :
            if design == towel:
                return True
            elif design.startswith(towel):
                if self.is_possible(design[len(towel):]):
                    return True
        return False
    
    def solve(self):
        count = 0
        for design in self.designs:
            if self.is_possible(design):
                count += 1
        return count
            
        

        
with open("day19/data.txt", "r") as file:
    data = file.readlines()      

myclass = LinenLayout(data)
print(myclass.solve())



