import re
from functools import cache

class ChronospatialComputer():
    
    def __init__(self, data):
        self.register_A, self.register_B, self.register_C, self.program_sequence = self.parse_data(data)

        
    def parse_data(self, data):
        program_sequence = []
        for line in data:
            line = line.strip()  # Remove any leading/trailing whitespace
            if line.startswith("Register A"):
                register_A = (int(line.split(":")[1].strip()))
            elif line.startswith("Register B"):
                register_B = (int(line.split(":")[1].strip()))
            elif line.startswith("Register C"):
                register_C = (int(line.split(":")[1].strip()))
            elif line.startswith("Program"):
                program_sequence = list(map(int, line.split(":")[1].strip().split(",")))
        return register_A, register_B, register_C, program_sequence
    
    def combo_operand(self, value, a, b, c):
            if 0 <= value <= 3 :
                return value
            if value == 4:
                return a
            if value == 5:
                return b
            if value == 6:
                return c
            
    def compute_output_programm_sequence(self, register_A):
        
        instruction_pointer = 0
        output = []
        
        a = register_A
        b = 0
        c = 0
    
        
        while instruction_pointer < len(self.program_sequence):

            opcode = self.program_sequence[instruction_pointer]
            operand = self.program_sequence[instruction_pointer + 1]
            
            if opcode == 0:
                a = a // (2**self.combo_operand(operand,a,b,c))
            elif opcode == 1:
                b = b^operand
            elif opcode == 2:
                b = self.combo_operand(operand,a,b,c) % 8
            elif opcode == 3:
                if a!= 0:
                    instruction_pointer = operand -2
            elif opcode == 4:
                b = b^c
            elif opcode == 5:
                output.append(self.combo_operand(operand,a,b,c) % 8)
            elif opcode == 6: 
                b = a // (2 ** self.combo_operand(operand,a,b,c))
            elif opcode == 7:  
                c = a// (2 ** self.combo_operand(operand,a,b,c)) 
                
            instruction_pointer += 2         
        
        return output
    
    def compute_output_programm_sequence_stop_at_first_output(self, register_A):
        
        instruction_pointer = 0
        output = []
        
        a = register_A
        b = 0
        c = 0
    
        
        while instruction_pointer < len(self.program_sequence):

            opcode = self.program_sequence[instruction_pointer]
            operand = self.program_sequence[instruction_pointer + 1]
            
            if opcode == 0:
                a = a // (2**self.combo_operand(operand,a,b,c))
            elif opcode == 1:
                b = b^operand
            elif opcode == 2:
                b = self.combo_operand(operand,a,b,c) % 8
            elif opcode == 3:
                if a!= 0:
                    instruction_pointer = operand -2
            elif opcode == 4:
                b = b^c
            elif opcode == 5:
                return self.combo_operand(operand,a,b,c) % 8
            elif opcode == 6: 
                b = a // (2 ** self.combo_operand(operand,a,b,c))
            elif opcode == 7:  
                c = a// (2 ** self.combo_operand(operand,a,b,c)) 
                
            instruction_pointer += 2         
        
        return output
       
    @cache 
    def find_registerA_recursively(self, index_programm, register_A):
        if index_programm < 0:
            print(register_A)
            return True
        for n in range( 8 ):
            register_A_tmp =  register_A << 3 | n # test all possibilites for last 3 digits
            output = self.compute_output_programm_sequence_stop_at_first_output(register_A_tmp)
            if output == self.program_sequence[index_programm] and self.find_registerA_recursively(index_programm - 1, register_A << 3 | n):
                return True
        return False
    
    

    
    def solve(self):
        if not self.find_registerA_recursively(len(self.program_sequence)-1, 0):
            print('No solution')

            
        
with open("day17/sample.txt", "r") as file:
    data = file.readlines()       


my_class = ChronospatialComputer(data)

my_class.solve()

