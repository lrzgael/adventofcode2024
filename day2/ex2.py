
# open file
with open("sample.txt", "r") as file:
    # content = file.read()
    lines = file.readlines()
    data = [list(map(int, line.split())) for line in lines]

def is_safe_first_condition(report):
    if report == sorted(report):
        return True
    if report == sorted(report, reverse=True):
        return True
    return False

def is_safe_second_condition(report):
    for i in range(len(report)-1):
        val_current = report[i+1]
        val_prev = report[i]
        if val_current == val_prev or abs(val_current-val_prev)>3:
            return False
    return True

def is_safe(report):
    if is_safe_first_condition(report) and is_safe_second_condition(report):
        return True
    for i in range(len(report)):
        candidate = report[:i] + report[i + 1 :]
        if is_safe_first_condition(candidate) and is_safe_second_condition(candidate):
            return True
    return False

count = 0
for report in data:
    if is_safe(report): count+=1

print(count)
    



