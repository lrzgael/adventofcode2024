def process_data(grid, pattern="XMAS"):
    Nrows = len(grid)
    Ncols = len(grid[0])
    pattern_len = len(pattern)
    
    # Initialize a result grid filled with '.'
    result = [['.' for _ in range(Ncols)] for _ in range(Nrows)]
    count = 0
    
    # Identofy patterns and add them to the result grid
    # Horizontal (left-to-right)
    for r in range(Nrows):
        for c in range(Ncols - pattern_len + 1):
            str = grid[r][c:c + pattern_len]
            if str == pattern:
                for i in range(pattern_len):
                    result[r][c + i] = pattern[i]
                count += 1
            if str == pattern[::-1]:
                for i in range(pattern_len):
                    result[r][c + i] = pattern[pattern_len - i -1]
                count += 1
                
    
    # Vertical (top-to-bottom)
    for r in range(Nrows - pattern_len + 1):
        for c in range(Ncols):
            str = ''.join(grid[r + i][c] for i in range(pattern_len))
            if str == pattern:
                for i in range(pattern_len):
                    result[r + i][c] = pattern[i]
                count += 1
            if str == pattern[::-1]:
                for i in range(pattern_len):
                    result[r+i][c] = pattern[pattern_len - i -1]
                count += 1
    
    # Diagonal (top-left to bottom-right)
    for r in range(Nrows - pattern_len + 1):
        for c in range(Ncols - pattern_len + 1):
            str = ''.join(grid[r + i][c + i] for i in range(pattern_len))
            if str == pattern:
                for i in range(pattern_len):
                    result[r + i][c + i] = pattern[i]
                count += 1
            if str == pattern[::-1]:
                for i in range(pattern_len):
                    result[r + i][c + i] = pattern[pattern_len - i -1]
                count += 1
    
    # Diagonal (top-right to bottom-left)
    for r in range(Nrows - pattern_len + 1):
        for c in range(pattern_len - 1, Ncols):
            str = ''.join(grid[r + i][c - i] for i in range(pattern_len))
            if str == pattern:
                for i in range(pattern_len):
                    result[r + i][c - i] = pattern[i]
                count += 1
            if str == pattern[::-1]:
                for i in range(pattern_len):
                    result[r + i][c - i] = pattern[pattern_len - i -1]
                count += 1
    
    print(count)
    
    # Convert result back to a list of strings for display
    return [''.join(row) for row in result]

with open("day4/sample.txt", "r") as file:
    lines = file.read().splitlines()

# Process the grid
processed_data = process_data(lines)

# Print the output grid
for row in processed_data:
    print(row)

    
    
