# Write your solution here
# check row:
def correct_row(sudoku:list):
    for row in sudoku:
        check_list1=[]
        for item in row:
            if item >0 and item in check_list1:
                return False
            check_list1.append(item)
    return True
# check column:
def correct_column(sudoku:list):
    column_list=[0,1,2,3,4,5,6,7,8]
    for i in column_list:   
        check_list2=[]
        for row in sudoku:
            if row[i]>0 and row[i] in check_list2:
                return False
            check_list2.append(row[i])
    return True
# check block
def block_correct(sudoku: list):
    for num_row in range(0,7,3):
        for num_column in range(0,7,3):
            check_list=[]
            for i in range (num_row,num_row+3):
                for j in range(num_column,num_column+3):
                    if sudoku[i][j]>0 and sudoku[i][j] in check_list:
                        return False
                    check_list.append(sudoku[i][j])
    return True
# check sudoku:
def sudoku_grid_correct(sudoku: list):
    if not correct_row(sudoku):
        return False
    if not correct_column(sudoku):
        return False
    if not block_correct(sudoku):
        return False
    return True


if __name__ == "__main__":
    sudoku1 = [
        [9, 0, 0, 0, 8, 0, 3, 0, 0],
        [2, 0, 0, 2, 5, 0, 7, 0, 0],
        [0, 2, 0, 3, 0, 0, 0, 0, 4],
        [2, 9, 4, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 7, 3, 0, 5, 6, 0],
        [7, 0, 5, 0, 6, 0, 4, 0, 0],
        [0, 0, 7, 8, 0, 3, 9, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 0, 3],
        [3, 0, 0, 0, 0, 0, 0, 0, 2]
    ]

    sudoku2 = [
        [2, 6, 7, 8, 3, 9, 5, 0, 4],
        [9, 0, 3, 5, 1, 0, 6, 0, 0],
        [0, 5, 1, 6, 0, 0, 8, 3, 9],
        [5, 1, 9, 0, 4, 6, 3, 2, 8],
        [8, 0, 2, 1, 0, 5, 7, 0, 6],
        [6, 7, 4, 3, 2, 0, 0, 0, 5],
        [0, 0, 0, 4, 5, 7, 2, 6, 3],
        [3, 2, 0, 0, 8, 0, 0, 5, 7],
        [7, 4, 5, 0, 0, 3, 9, 0, 1]
    ]

    sudoku3 = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    print(sudoku_grid_correct(sudoku1))
    print(sudoku_grid_correct(sudoku2))
    print(sudoku_grid_correct(sudoku3))
