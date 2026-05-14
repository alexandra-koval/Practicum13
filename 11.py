board = [["5","3",".",".","7",".",".",".","."],
         ["6",".",".","1","9","5",".",".","."],
         [".","9","8",".",".",".",".","6","."],
         ["8",".",".",".","6",".",".",".","3"],
         ["4",".",".","8",".","3",".",".","1"],
         ["7",".",".",".","2",".",".",".","6"],
         [".","6",".",".",".",".","2","8","."],
         [".",".",".","4","1","9",".",".","5"],
         [".",".",".",".","8",".",".","7","9"]]

def dot(a):
    while '.' in a:
        a.remove('.')
    return a

def lines(b):
    for i in b:
        if len(dot(i)) != len(set(dot(i))):
            return 0
    return 1

def cols(b):
    s = []
    for i in range(0,9):
        s.append([a[i] for a in b])
    return s

def squares(b):
    a = []
    for line in range(0,9,3):
        for col in range(0,9,3):
            s = []
            for i in range(0,3):
                for j in range(0,3):
                    s.append(b[line+i][col+j])
            a.append(s)
    return a

cl = cols(board)
sq = squares(board)
if lines(board) and lines(cl) and lines(sq):
    print(True)
else:
    print(False)