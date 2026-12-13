def queen_position(xy):
    x = '87654321'.index(xy[1])
    y = 'abcdefgh'.index(xy[0])
    m = [['.']*8 for i in range(8)]

    for i in range(8):
        for j in range(8):
            if i == x or j == y:
                m[i][j] = '*'   
        if x >= i and y >= i:
            m[x-i][y-i] = '*'
        if x+i <= 7 and y+i <= 7:
            m[x+i][y+i] = '*'
        if x >= i and y+i <= 7:
            m[x-i][y+i] = '*'
        if x+i <= 7 and y >= i:
            m[x+i][y-i] = '*'

    m[x][y] = 'Q'

    for i in range(8):
        print(*m[i])
queen_position(input("Enter the queen's position: "))
