# Write your solution here
def print_sudoku(sudoku:list):
    r=0
    for row in sudoku:
        i=0
        for item in row:
            i+=1
            if item==0:
                item="_"
            m=f"{item} "
            if i%3==0 and i<9:
                m+=" "
            print(m,end="")
        print()
        r+=1
        if r%3==0 and r<9:
            print()
def copy_and_add(sudoku: list, row_no: int, column_no: int, number: int):
    new_sudoku=[]
    for a in range (0,9):
        new_row=[]
        for b in range(0,9):
            new_row.append(sudoku[a][b])
        new_sudoku.append(new_row)
    new_sudoku[row_no][column_no]=number
    return new_sudoku


if __name__=="__main__":
    sudoku=[
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]]
    grid_copy = copy_and_add(sudoku, 0, 0, 2)
    print("Original:")
    print_sudoku(sudoku)
    print()
    print("Copy:")
    print_sudoku(grid_copy)
    

