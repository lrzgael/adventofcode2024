import re
import copy
from functools import cache
from itertools import permutations, product



class KeypadConundrum:
    
    def __init__(self, data):
        self.codes = [list(line.strip()) for line in data]
        self.Ncodes = len(self.codes)
        
        numeric_keypad = [[7,8,9],[4,5,6],[1,2,3],[-1,0,'A']]
        self.numeric_keypad = {}
        for i in range(4):
            for j in range(3):
                self.numeric_keypad[str(numeric_keypad[i][j])] = (i,j)
                
        directional_keypad = [['-1', '^', 'A'], ['<', 'v', '>']]
        self.directional_keypad = {}
        for i in range(2):
            for j in range(3):
                self.directional_keypad[directional_keypad[i][j]] = (i,j)
                
        self.directions = {}
        self.directions['>'] = (0, 1)
        self.directions['v'] = (1, 0)
        self.directions['^'] = (-1, 0)
        self.directions['<'] = (0, -1)
    
        
    def get_possible_codes_from_keypad(self, code_init, keypad):
        
        (x,y) = keypad[code_init[0]]
        possible_codes = []
        parts = []
        for i in range(len(code_init)-1):
            elt = code_init[i+1]
            moves = []
            nx, ny = keypad[elt]
            dx, dy = nx-x, ny-y
                        
            if dy > 0:
                for k in range(abs(dy)): moves.append('>')
            elif dy < 0:
                for k in range(abs(dy)): moves.append('<')
            if dx <0:
                for k in range(abs(dx)): moves.append('^')
            elif dx > 0:
                for k in range(abs(dx)): moves.append('v')            
            
            moves = "".join(moves)
            moves = list(set(["".join(k) + "A" for k in permutations(moves)]))
            
            admissible_moves = []
            for move in moves:
                add = True
                nxt, nyt = x, y
                for elt in move[:-1]:
                    dx, dy = self.directions[elt]
                    nxt, nyt = nxt +dx, nyt + dy
                    if (nxt,nyt) == keypad['-1']:
                        add = False
                        break
                if add:
                    admissible_moves.append(move)
                    
            parts.append(admissible_moves)
            x,y = nx,ny
            
        return ["".join(k) for k in product(*parts)] 
    
      
    @cache
    def get_complexity(self, start, end, Nrobots):
        
        keypad = self.directional_keypad
        # print(Nrobots, "  " * Nrobots, start, end)
        if Nrobots == 1:
            return min([len(k) for k in self.get_possible_codes_from_keypad([start, end], keypad)])

        possible_codes = self.get_possible_codes_from_keypad([start, end], keypad)
        bestcost = 10**20
        for code in possible_codes:
            code = "A" + code
            cost = 0
            for i in range(len(code)-1):
                start, end = code[i], code[i+1]
                cost += self.get_complexity(start, end, Nrobots-1)
                
            bestcost = min(bestcost, cost)
        
        return bestcost
                                   
    
    def get_bestcomplexity(self, code_init):
        
        possible_codes1 = self.get_possible_codes_from_keypad(["A"]+ code_init, self.numeric_keypad)    
        
        possible_costs = []
        for code in possible_codes1:
            code = "A" + code
            cost = 0
            for i in range(len(code)-1):
                start, end = code[i], code[i+1]
                cost += self.get_complexity(start, end, 25)
            possible_costs.append(cost)
        
        return min(possible_costs)
    
    def solve(self):
        count = 0
        for code in self.codes:  
            cost = self.get_bestcomplexity(code)
            count += int("".join(code[:-1])) * cost
        
        return count                         
        
with open("day21/data.txt", "r") as file:
    data = file.readlines()   


myclass = KeypadConundrum(data)
print(myclass.solve())






