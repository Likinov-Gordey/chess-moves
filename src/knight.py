def knight_position(xy):
    x = '87654321'.index(xy[1])
    y = 'abcdefgh'.index(xy[0])
    m = [['.'] * 8 for _ in range(8)]

    m[x][y] = 'N'
    a = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
         (1, -2), (1, 2), (2, -1), (2, 1)]
    for k in range(len(a)):
        if 0 <= x + a[k][0] < 8 and 0 <= y + a[k][1] < 8:
            m[x + a[k][0]][y + a[k][1]] = '*'

    for i in range(8):
        print(*m[i])
knight_position(input("Enter the knight's position: "))
