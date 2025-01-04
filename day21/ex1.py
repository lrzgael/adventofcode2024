import re
import copy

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
        x, y = keypad['A']
        possible_codes = []
        parts = []
        for elt in code_init:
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
    
    def get_key_keypad(self, x,y,keypad):
        for key in keypad :
            if keypad[key] == (x,y): return key
    
    def apply_directional_code(self, code, keypad):
        
        x,y = keypad['A']
        code_output = []
        
        for move in code:
            if move == 'A':
                code_output.append(self.get_key_keypad(x,y,keypad))
            elif move == '^':
                x,y = x-1, y
            elif move == 'v':
                x,y = x+1, y
            elif move == '>':
                x,y = x, y+1
            elif move == '<':
                x,y = x, y-1
                
        return code_output
        
    
    
    def get_bestcode(self, code_init):
        possible_codes1 = self.get_possible_codes_from_keypad(code_init, self.numeric_keypad)
        
        possible_codes2 = []
        for code in possible_codes1:
            possible_codes2.extend(self.get_possible_codes_from_keypad(code, self.directional_keypad))
            
        possible_codes3 = []
        for code in possible_codes2:
            possible_codes3.extend(self.get_possible_codes_from_keypad(code, self.directional_keypad))

        return min([len(x) for x in possible_codes3])
    
    def solve(self):
        count = 0
        for code in self.codes:  
            score = self.get_bestcode(code)
            # count += int("".join(code[:-1])) * score
            count +=  score
        
        return count
                          
        
with open("day21/sample.txt", "r") as file:
    data = file.readlines()   


myclass = KeypadConundrum(data)
print(myclass.solve())






