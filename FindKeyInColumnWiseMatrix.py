
"""
[
    [0,   1,  2,  3,  4], 
    [10, 11, 12, 13, 14], 
    [20, 21, 22, 23, 24], 
    [30, 31, 32, 33, 34], 
    [40, 41, 42, 43, 44]
]
"""

def init_matrix(xmax: int = 5, ymax: int = 5):
    row = []
    matrix = [];

    for y in range(0, ymax):
        for x in range (0, xmax):
            row.append(x + y * 10 + 2)
        matrix.append(row.copy())
        row.clear()
    return matrix


def print_matrix(matrix):
    out_text = ""
    for y in matrix:
            out_text += str(y) + "\n"
            
    print(out_text)
    print(str(matrix[2][3]))


def find_position_in_matrix(matrix, searchValue: int) -> str:
    i = len(matrix[0]) - 1
    j = 0

    while (i >= 0 and j < len(matrix)):
        if matrix[j][i] == searchValue:
             return "x:" + str(i) + ", y=" + str(j)

        if (matrix[j][i] > searchValue):
             i -= 1
        else:
             j += 1
    return "not found"


matrix = init_matrix(10, 10)
print_matrix(matrix)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=0)
print(" 0 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=23)
print("23 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=32)
print("32 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=44)
print("44 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=2)
print("2 Position : ", foundPos)

foundPos = find_position_in_matrix(matrix=matrix, searchValue=42)
print("42 Position : ", foundPos)
