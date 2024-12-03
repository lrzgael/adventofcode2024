import re
# open file
with open("sample.txt", "r") as file:
    content = file.read()

def extract_and_evaluate_mul_expressions(input_text):
    pattern = r"mul\((\d+),(\d+)\)" # parenthesis (\d+) in regex = capturing group to be extracted
    matches = re.findall(pattern, input_text)
    return sum([int(x) * int(y) for x, y in matches])

result = extract_and_evaluate_mul_expressions(content)
print(result)



