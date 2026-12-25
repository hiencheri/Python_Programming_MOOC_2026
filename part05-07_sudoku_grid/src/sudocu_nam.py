def check_list_valid(input_list):
    list_value = []
    result = True
    count = 0
    for item in input_list:
        if item in list_value:
            result = False
        if item not in list_value and item > 0:
            list_value.append(item)
    return result


def get_col_from_grid(grid_input, index_col):
    column_value = []
    for row in grid_input:
        column_value.append(row[index_col])
    return column_value


def get_block_from_grid(grid_input, index_block):
    # index_block like :  (0, 0), (0, 3), (0, 6), (3, 0), (3, 3), (3, 6), (6, 0), (6, 3) and (6, 6).
    first_row_index = index_block[0]
    first_col_index = index_block[1]
    list_range = (0, 1, 2)
    block_value = []
    for index_add_row in list_range:
        for index_add_col in list_range:
            cur_row_index = first_row_index + index_add_row
            cur_col_index = first_col_index + index_add_col
            block_value.append(grid_input[cur_row_index][cur_col_index])
    return block_value


def sudoku_grid_correct(grid_input):
    for row in grid_input:
        if not check_list_valid(row):
            print("error_row", row)
            return False
    column_list = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    for col_index in column_list:
        column_list = get_col_from_grid(grid_input, col_index)
        if not check_list_valid(column_list):
            print("error_col", col_index, column_list)

            return False
    index_block_list = (
        (0, 0), (0, 3), (0, 6),
        (3, 0), (3, 3), (3, 6),
        (6, 0), (6, 3), (6, 6)
    )
    for index_block in index_block_list:
        block_list = get_block_from_grid(grid_input, index_block)
        if not check_list_valid(block_list):
            print("error_block", index_block, block_list)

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
