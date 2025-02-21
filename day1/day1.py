import pandas
# open file
with open("day1_input.txt", "r") as file:
    # content = file.read()
    lines = file.readlines()

# Parse the data into a structured list of lists
data = [list(map(int, line.split())) for line in lines]

# Split into two different lists - ceci est un test
list1 = [row[0] for row in data]
list2 = [row[1] for row in data]


# print(list1)
# print(list2)

dist_total = 0;
for kk in range(len(list1)):
    min1 = min(list1)  
    min2 = min(list2)
    dist_total = dist_total + abs(min1-min2);
    list1.remove(min1)
    list2.remove(min2)

print(dist_total)

list1 = [row[0] for row in data]
list2 = [row[1] for row in data]
similarity_list = 0;
for kk in range(len(list1)):
    val = list1[kk];
    similarity_list = similarity_list + val*list2.count(val)
    
print(similarity_list)
