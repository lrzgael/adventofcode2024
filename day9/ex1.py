

with open("day9/data.txt", "r") as file:
    data = list(file.readlines())

disk_map = [int(val) for line in data for val in line.strip()]
Ndisk_map = len(disk_map)

def process_disk_map(disk_map):
    blocks = []
    freespace = []
    id = 0
    for i in range(Ndisk_map):
        if i%2 == 0:
            blocks.append([k for k in range(id, id + disk_map[i])])
            id += disk_map[i]
        else:
            freespace.extend([k for k in range(id, id + disk_map[i])])
            id += disk_map[i]
    return blocks, freespace

def compress(blocks, freespace):
    for i in range(1, len(blocks)+1):
        for k in range(1, len(blocks[-i])+1):
            if freespace and blocks[-i][-k] > freespace[0]:
                blocks[-i][-k] = freespace.pop(0)
            else:
                break
    return(blocks)

def visualisation_compressed_blocks(blocks_compressed):
    Nblocks = sum(len(block) for block in blocks)
    list2plot = [0 for k in range(Nblocks)]
    for i in range(len(blocks)):
        for j in range(len(blocks[i])):
            list2plot[blocks[i][j]] = i
    print(list2plot)

blocks, freespace = process_disk_map(disk_map)
blocks_compressed = compress(blocks, freespace)
# visualisation_compressed_blocks(blocks_compressed)
          
res = sum(i*sum(elts for elts in blocks_compressed[i]) for i in range(len(blocks_compressed))) 
print(res)       

    
