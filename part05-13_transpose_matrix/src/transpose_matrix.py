# Write your solution here
def transpose(matrix: list):
    for i in range(0,len(matrix[0])):
        for j in range(i+1,len(matrix[0])):
            a= matrix[i][j]
            matrix[i][j]=matrix[j][i]
            matrix[j][i]=a
    for row in matrix:
        print(row)
if __name__=="__main__":
    matrix=[
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]]
    transpose(matrix)
    