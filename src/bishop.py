def bishop_position(xy):
    x = '87654321'.index(xy[1])
    y = 'abcdefgh'.index(xy[0])
    m = [['.'] * 8 for _ in range(8)]

    for i in range(8):
        for k in (1, -1):
            if 0 <= x + k*i <= 7 and 0 <= y + k*i <= 7:
                m[x + k*i][y + k*i] = '*'
            if 0 <= x - k*i <= 7 and 0 <= y + k*i <= 7:
                m[x - k*i][y + k*i] = '*'

    m[x][y] = 'B'
    for i in range(8):
        print(*m[i])
bishop_position(input("Enter the bishop's position: "))
