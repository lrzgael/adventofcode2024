def count_X_MAS(grid, pattern=['M', 'A', 'S']):
    Nrows = len(grid)
    Ncols = len(grid[0])
    pattern_len = len(pattern)
    
    count = 0
    
    # Identify 
    # Browe only the interior grid in search for "A"
    for r in range(1,Nrows-1):
        for c in range(1,Ncols-1):
            if grid[r][c] == "A":
                if ([grid[r-1][c-1], grid[r][c], grid[r+1][c+1]] == pattern or [grid[r-1][c-1], grid[r][c], grid[r+1][c+1]]== pattern[::-1]):     
                    if([grid[r-1][c+1], grid[r][c], grid[r+1][c-1]] == pattern or [grid[r-1][c+1], grid[r][c], grid[r+1][c-1]] == pattern[::-1]):
                        count+=1
            

    
    # Convert result back to a list of strings for display
    return count

with open("data.txt", "r") as file:
    lines = file.read().splitlines()

# Process the grid
print(count_X_MAS(lines))


    
    
