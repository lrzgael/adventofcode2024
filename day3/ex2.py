import re
# open file
with open("sample.txt", "r") as file:
    content = file.read()

def extract_patterns(text):
    patterns = r'mul\(\d+,\d+\)|do\(\)|don\'t\(\)'
    return re.findall(patterns, text)
  
def evaluate_mul_expressions(list):
    result = 0
    mul_abled = True
    for pattern in list:
        if pattern.startswith('mul') and mul_abled:
            numbers = re.findall(r'\d+', pattern)
            x, y = map(int, numbers)  # Convert extracted numbers to integers
            result += x * y
        elif pattern == "don't()":
            mul_abled = False
        elif pattern == "do()":
            mul_abled = True
    return result
  
list = extract_patterns(content)
result = evaluate_mul_expressions(list)
print(list)
print(result)



