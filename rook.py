def rook_position(xy):
    y = 'abcdefgh'.index(xy[0])
    x = '87654321'.index(xy[1])
    m = [['.'] * 8 for _ in range(8)] 

    for i in range(8):
        m[i][y] = '*'
        m[x][i] = '*'

    m[x][y] = 'R'
    for i in range(8):
        print(*m[i])
rook_position(input("Enter rook's position: "))
    
