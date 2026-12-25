# write your solution here
def new_list():
   with open("matrix.txt") as file:
        lists=[]
        for row in file:
            list=[]
            row=row.replace("\n","")
            numbers=row.split(",")
            for number in numbers:
                list.append(int(number))
            lists.append(list)
        return lists
def row_sums():
    matrix=new_list()
    row_sums=[]
    for row in matrix:
        row_sum=0
        for item in row:
            row_sum+=item
        row_sums.append(row_sum)
    return row_sums
def matrix_sum():
    all_list= row_sums()
    sum_matrix= sum(all_list)
    return sum_matrix
def matrix_max():
    matrixs=new_list()
    max=0
    start=True
    for row in matrixs:
        for item in row:
            if start or item>max:
                max=item
                start=False
    return max





if __name__=="__main__":
    print(new_list())
    print(row_sums())
    print(matrix_sum())
    print(matrix_max())
            


