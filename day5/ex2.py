# open files
with open("day5/data_pages.txt", "r") as file:
    data = file.read().strip().split("\n")
    pages = [list(map(int, item.split(','))) for item in data]    

with open("day5/data_ordering_rules.txt", "r") as file:  
    data = file.read()

list1 = []
list2 = []

for line in data.strip().split("\n"):
    num1, num2 = map(int, line.split('|'))
    list1.append(num1)
    list2.append(num2)

max = max(list1)
ordering_rules = [[] for i in range(max+1)]
for k in range(max+1):
     index_list1 = [i for i, val in enumerate(list1) if val == k]
     for j in range(len(index_list1)):
         ordering_rules[k].append(list2[index_list1[j]])


def is_valid(update, ordering_rules):
    for i in range(len(update)):
        for j in range(i+1, len(update)):
            if update[j] not in ordering_rules[update[i]]:
                return False
    return True

def one_correction(update, ordering_rules):
    for i in range(len(update)):
        for j in range(i+1, len(update)):
            if update[j] not in ordering_rules[update[i]]:
                update[i], update[j] = update[j], update[i]
                return False, update
    return True, update

non_valid_pages = []
for i in range(len(pages)):
    if not is_valid(pages[i], ordering_rules): non_valid_pages.append(pages[i])


sum = 0
has_to_iterate = True
N_corrected_pages = 0
N_non_valid_pages = len(non_valid_pages)
while has_to_iterate:
     new_non_valid_pages = []
     for update in non_valid_pages:
         is_valid_update, newupdate = one_correction(update, ordering_rules)
         if is_valid_update:
             sum += update[len(update) // 2]
             N_corrected_pages += 1
         else: new_non_valid_pages.append(newupdate)
     
     if N_corrected_pages == N_non_valid_pages: 
         has_to_iterate = False
     else:
         non_valid_pages = new_non_valid_pages.copy()

                 
print("sum:", sum)    
