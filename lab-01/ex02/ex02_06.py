input_str = input('Nhập X, Y (ví dụ 3,5): ')
dimensions = [int(x) for x in input_str.split(',')]
row_num = dimensions[0]
col_num = dimensions[1]
matrix = [[0 for _ in range(col_num)] for _ in range(row_num)]
for row in range(row_num):
    for col in range(col_num):
        matrix[row][col] = row * col
print(matrix)
