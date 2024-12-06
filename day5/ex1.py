
# open files
with open("day5/data_pages.txt", "r") as file:
    data = file.read().strip().split("\n")
    pages = [list(map(int, item.split(','))) for item in data]
    
# print("pages:", pages)

with open("day5/data_ordering_rules.txt", "r") as file:  
    data = file.read()

list1 = []
list2 = []

for line in data.strip().split("\n"):
    num1, num2 = map(int, line.split('|'))
    list1.append(num1)
    list2.append(num2)

# print("list1:", list1)
# print("list2:", list2)
# print("data:", data.strip().split("\n"))

max = max(list1)
ordering_rules = [[] for i in range(max+1)]
for k in range(max+1):
     index_list1 = [i for i, val in enumerate(list1) if val == k]
     for j in range(len(index_list1)):
         ordering_rules[k].append(list2[index_list1[j]])

# print("ordering_rules:", ordering_rules)    

def is_valid(update, ordering_rules):
    for i in range(len(update)):
        for j in range(i+1, len(update)):
            if update[j] not in ordering_rules[update[i]]:
                return False
    return True

sum = 0
for page in pages:
    if is_valid(page, ordering_rules):
        sum += page[len(page) // 2]

print(sum)

