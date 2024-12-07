
with open("day7/data.txt", "r") as file:
    data = file.read().splitlines()
  
equations_val = []
equations_numbers = []
for line in data:
     test_value, numbers = line.split(":")
     equations_val.append(int(test_value))
     equations_numbers.append([*map(int, numbers.strip().split())])

# print(equations_val)  
# print(equations_numbers)

def concatenation_operator(a,b):
    return int(str(a)+str(b))

res = 0
for i in range(len(equations_val)):
    candidates_tree = [equations_numbers[i][0]]
    for j in range(1,len(equations_numbers[i])):
        number_curr = equations_numbers[i][j]
        candidates_tmp = []
        for number in candidates_tree:
            candidates_tmp.append(number+number_curr)
            candidates_tmp.append(number*number_curr)
            candidates_tmp.append(concatenation_operator(number, number_curr))
        candidates_tree = candidates_tmp
    if equations_val[i] in candidates_tree:
        res += equations_val[i]

print(res)
        
                      




    
    





                 




    
    
