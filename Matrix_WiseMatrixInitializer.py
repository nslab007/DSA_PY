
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