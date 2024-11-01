


def find_position_in_matrix(matrix, searchValue: int) -> str:
    i = len(matrix[0]) - 1
    j = 0

    while (i > 0 or j < matrix.count):
        if matrix[j][i] == searchValue:
             return "x:" + str(i) + ", y=" + str(j)

        if (matrix[j][i] > searchValue):
             i -= 1
        else:
             j += 1
    return "not found"

"""
[
    [0,   1,  2,  3,  4], 
    [10, 11, 12, 13, 14], 
    [20, 21, 22, 23, 24], 
    [30, 31, 32, 33, 34], 
    [40, 41, 42, 43, 44]
]
"""

row = []
matrix = [];

for y in range(0, 5):
    for x in range (0, 5):
        row.append(x + y * 10)
    matrix.append(row.copy())
    row.clear()



out_text = ""
for y in matrix:
        out_text += str(y) + "\n"
        
print(out_text)
print(str(matrix[2][3]))


foundPos = find_position_in_matrix(matrix=matrix, searchValue=23)
print("Position : ", foundPos)




