matrix =[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(matrix[1][1]) # vi tr o hang 1 cot 1
print(matrix[0][2]) # vi tri o hang 0 cot 2

for colum in matrix:
    for row in colum:
        print(row, end=' ')
    print()  # In ra mỗi hàng trên một dòng mới