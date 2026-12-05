with open('./input.txt', 'r') as input:
    matrix = []
    for row_str in input:
        row_l = list(row_str)
        if len(row_l) > 0 and row_l[-1] == '\n':
            row_l = row_l[:-1]
        matrix.append(row_l)

    rows = len(matrix)
    cols = len(matrix[0])
    
    top_left_corners = set()
    for i in range(rows):
        for k in range(cols):
            if matrix[i][k] == '.':
                continue
            
            for x in range(rows):
                if i != x and matrix[x][k] == '#':
                    diff = abs(i - x)
                    for y in [k - diff, k + diff]:
                        if y < 0 or y >= cols:
                            continue
                        
                        if k != y and matrix[i][y] == '#' and matrix[x][y] == '#':
                            if i > x and k > y:
                                top_left_corners.add((x, y, diff * diff))
                            elif i > x and k < y:
                                top_left_corners.add((x, k, diff * diff))
                            elif i < x and k > y:
                                top_left_corners.add((i, y, diff * diff))
                            else:
                                top_left_corners.add((i, k, diff * diff))
                            
    print(f"Part One: {len(top_left_corners)}")