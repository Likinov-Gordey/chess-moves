def knight_position(xy):
    x = '87654321'.index(xy[1])
    y = 'abcdefgh'.index(xy[0])
    m = [['.'] * 8 for _ in range(8)]

    for i in range(8):
        for j in range(8):
            if i == x and j == y:
                m[i][j] = 'N'
                a = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                     (1, -2), (1, 2), (2, -1), (2, 1)]
                for k in range(len(a)):
                    if 0 <= i + a[k][0] < 8 and 0 <= j + a[k][1] < 8:
                        m[i + a[k][0]][j + a[k][1]] = '*'
                break

    for i in range(8):
        print(*m[i])
knight_position(input("Enter the knight's position: "))
