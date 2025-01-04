import re

class ChronospatialComputer():
    
    def __init__(self, data):
        self.register_A, self.register_B, self.register_C, self.program_sequence = self.parse_data(data)
        self.register_A = int('101101111001101', 2)


        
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
    
    def combo_operand(self, value):
            if 0 <= value <= 3 :
                return value
            if value == 4:
                return self.register_A
            if value == 5:
                return self.register_B
            if value == 6:
                return self.register_C
            
    
    def compute_output_programm_sequence(self):
        
        instruction_pointer = 0
        output = []
    
        
        while instruction_pointer < len(self.program_sequence):

            opcode = self.program_sequence[instruction_pointer]
            operand = self.program_sequence[instruction_pointer + 1]
            
            if opcode == 0:
                self.register_A = self.register_A // (2**self.combo_operand(operand))
            elif opcode == 1:
                self.register_B = self.register_B^operand
            elif opcode == 2:
                self.register_B = self.combo_operand(operand) % 8
            elif opcode == 3:
                if self.register_A != 0:
                    instruction_pointer = operand
                    continue
            elif opcode == 4:
                self.register_B = self.register_B^self.register_C
            elif opcode == 5:
                output.append(self.combo_operand(operand) % 8)
            elif opcode == 6: 
                self.register_B = self.register_A // (2 ** self.combo_operand(operand))
            elif opcode == 7:  
                self.register_C = self.register_A // (2 ** self.combo_operand(operand)) 
                
            instruction_pointer += 2         
        
        return ",".join(map(str, output))
        

              

        
with open("day17/data.txt", "r") as file:
    data = file.readlines()       


my_class = ChronospatialComputer(data)
print(my_class.compute_output_programm_sequence())


