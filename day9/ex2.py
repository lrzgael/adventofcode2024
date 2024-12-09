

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
            freespace.append([k for k in range(id, id + disk_map[i])])
            id += disk_map[i]
    return blocks, freespace

def compress(blocks, freespace):
    for i in range(1, len(blocks)+1):
        if freespace:
            for k in range(len(freespace)):
                if len(freespace[k])>=len(blocks[-i]) and freespace[k][0] < blocks[-i][0]:
                    if len(freespace[k])==len(blocks[-i]):
                        blocks[-i] = freespace.pop(k)
                        break
                    else: #len(freespace[k])>len(blocks[-i]) 
                        blocks[-i] = freespace[k][0:len(blocks[-i])]
                        del freespace[k][0:len(blocks[-i])]
                        break
                                
    return(blocks)

blocks, freespace = process_disk_map(disk_map)
blocks_compressed = compress(blocks, freespace)
# visualisation_compressed_blocks(blocks_compressed)
          
res = sum(i*sum(elts for elts in blocks_compressed[i]) for i in range(len(blocks_compressed))) 
print(res)       

    
