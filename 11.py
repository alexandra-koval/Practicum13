board = [["5","3",".",".","7",".",".",".","."],
         ["6",".",".","1","9","5",".",".","."],
         [".","9","8",".",".",".",".","6","."],
         ["8",".",".",".","6",".",".",".","3"],
         ["4",".",".","8",".","3",".",".","1"],
         ["7",".",".",".","2",".",".",".","6"],
         [".","6",".",".",".",".","2","8","."],
         [".",".",".","4","1","9",".",".","5"],
         [".",".",".",".","8",".",".","7","9"]]


def remove_dots(cell_list):
    """Remove all '.' from a list and return it"""
    while '.' in cell_list:
        cell_list.remove('.')
    return cell_list


def check_duplicates(board_part):
    """Check rows/columns/boxes for duplicate digits"""
    for row in board_part:
        if len(remove_dots(row)) != len(set(remove_dots(row))):
            return 0
    return 1


def get_columns(board):
    """Convert board: turn rows into columns"""
    columns_list = []
    for col_index in range(0, 9):
        columns_list.append([row[col_index] for row in board])
    return columns_list


def get_boxes(board):
    """Split board into 9 boxes of size 3x3"""
    boxes_list = []
    for box_row_start in range(0, 9, 3):
        for box_col_start in range(0, 9, 3):
            one_box = []
            for i in range(0, 3):
                for j in range(0, 3):
                    one_box.append(board[box_row_start + i][box_col_start + j])

            boxes_list.append(one_box)
    return boxes_list


all_columns = get_columns(board)
all_boxes = get_boxes(board)

if check_duplicates(board) and check_duplicates(all_columns) \
        and check_duplicates(all_boxes):
    print(True)
else:
    print(False)
